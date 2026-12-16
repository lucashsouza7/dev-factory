#!/usr/bin/env python3
"""Dev Factory Ollama Local-Model Advisor (DF-004).

Detects host hardware specs (RAM, CPU, GPU/VRAM or Apple Silicon unified memory),
reserves safe headroom for the OS and Docker containers, compares locally installed
Ollama models against a curated (and optionally online-checked) catalog, and
recommends the best balanced model for the machine.

Zero external dependencies (Python 3 standard library only).
"""

from __future__ import annotations

import argparse
import json
import os
import pathlib
import platform
import re
import shutil
import subprocess
import sys
import urllib.error
import urllib.request
from dataclasses import asdict, dataclass

OLLAMA_LIBRARY_URL = "https://ollama.com/library"
OLLAMA_LOCAL_TAGS_URL = "http://127.0.0.1:11434/api/tags"
RUNTIME_OVERHEAD_FACTOR = 1.25


@dataclass(frozen=True)
class HardwareProfile:
    os_name: str
    arch: str
    cpu_cores: int
    total_ram_gb: float
    gpu_name: str
    gpu_vram_gb: float | None
    unified_memory: bool
    docker_detected: bool


@dataclass(frozen=True)
class MemoryBudget:
    total_ram_gb: float
    os_reserve_gb: float
    docker_reserve_gb: float
    safe_model_budget_gb: float
    limiting_factor: str


@dataclass(frozen=True)
class InstalledModel:
    name: str
    size_gb: float | None
    modified: str = ""


@dataclass(frozen=True)
class ModelCandidate:
    name: str
    family: str
    params_b: float
    download_gb: float
    use_case: str  # general | coding | reasoning
    quality_score: int
    released: str
    notes: str

    @property
    def runtime_gb(self) -> float:
        return round(self.download_gb * RUNTIME_OVERHEAD_FACTOR, 2)


# Curated open-source Ollama models ordered across memory tiers (Q4_K_M / default tags).
DEFAULT_CATALOG: tuple[ModelCandidate, ...] = (
    ModelCandidate("llama3.2:3b", "llama3.2", 3.2, 2.0, "general", 68, "2024-09", "Fast lightweight fallback for low-RAM hosts"),
    ModelCandidate("qwen3:4b", "qwen3", 4.0, 2.6, "general", 76, "2025-04", "Compact general model with strong instruction following"),
    ModelCandidate("gemma3:4b", "gemma3", 4.0, 3.3, "general", 75, "2025-03", "Balanced small multimodal-capable local model"),
    ModelCandidate("qwen3:8b", "qwen3", 8.0, 5.2, "general", 84, "2025-04", "Strong everyday default for 16 GB machines with Docker"),
    ModelCandidate("gemma3:12b", "gemma3", 12.0, 8.1, "general", 86, "2025-03", "High-quality mid-size model for 24 GB+ hosts"),
    ModelCandidate("qwen3:14b", "qwen3", 14.8, 9.3, "general", 90, "2025-04", "Best balanced 14B general + structured output model"),
    ModelCandidate("mistral-small3.1:24b", "mistral-small3.1", 24.0, 15.0, "general", 92, "2025-03", "Strong 24B general model for 32 GB+ machines"),
    ModelCandidate("gemma3:27b", "gemma3", 27.0, 17.0, "general", 93, "2025-03", "High-accuracy 27B model for 36 GB+ unified/GPU hosts"),
    ModelCandidate("qwen3:30b-a3b", "qwen3", 30.5, 18.5, "general", 95, "2025-04", "Fast MoE (3B active) with flagship quality on 36 GB+ hosts"),
    ModelCandidate("qwen3:32b", "qwen3", 32.8, 20.0, "general", 96, "2025-04", "Dense 32B flagship for 48 GB+ machines"),
    ModelCandidate("qwen2.5-coder:7b", "qwen2.5-coder", 7.6, 4.7, "coding", 84, "2024-11", "Fast local coding assistant for 16 GB hosts"),
    ModelCandidate("qwen2.5-coder:14b", "qwen2.5-coder", 14.8, 9.0, "coding", 91, "2024-11", "Balanced local coding model for 24 GB+ hosts"),
    ModelCandidate("qwen2.5-coder:32b", "qwen2.5-coder", 32.8, 19.8, "coding", 96, "2024-11", "Top open-source local coding model for 48 GB+ hosts"),
    ModelCandidate("deepseek-r1:8b", "deepseek-r1", 8.0, 4.9, "reasoning", 82, "2025-01", "Compact reasoning model for 16 GB hosts"),
    ModelCandidate("deepseek-r1:14b", "deepseek-r1", 14.8, 9.0, "reasoning", 89, "2025-01", "Balanced reasoning model for 24 GB+ hosts"),
    ModelCandidate("deepseek-r1:32b", "deepseek-r1", 32.8, 19.8, "reasoning", 95, "2025-01", "Heavy reasoning model for 48 GB+ hosts"),
)


def _run_cmd(args: list[str], timeout: float = 5.0) -> str | None:
    try:
        proc = subprocess.run(
            args,
            capture_output=True,
            text=True,
            timeout=timeout,
            check=False,
        )
    except (OSError, subprocess.SubprocessError):
        return None
    if proc.returncode != 0:
        return None
    return proc.stdout.strip()


def parse_size_to_gb(raw: str) -> float | None:
    """Parse human-readable size strings like '9.3 GB' or '850 MB' into GiB."""
    match = re.search(r"(\d+(?:\.\d+)?)\s*(TB|TiB|GB|GiB|MB|MiB|KB|KiB|B)\b", raw, re.IGNORECASE)
    if not match:
        return None
    value = float(match.group(1))
    unit = match.group(2).lower()
    factors = {
        "tb": 1024.0,
        "tib": 1024.0,
        "gb": 1.0,
        "gib": 1.0,
        "mb": 1.0 / 1024.0,
        "mib": 1.0 / 1024.0,
        "kb": 1.0 / (1024.0 * 1024.0),
        "kib": 1.0 / (1024.0 * 1024.0),
        "b": 1.0 / (1024.0**3),
    }
    return round(value * factors[unit], 2)


def _detect_ram_gb(os_name: str) -> float:
    if os_name == "Darwin":
        out = _run_cmd(["sysctl", "-n", "hw.memsize"])
        if out and out.isdigit():
            return round(int(out) / (1024**3), 2)
    elif os_name == "Linux":
        meminfo = pathlib.Path("/proc/meminfo")
        if meminfo.is_file():
            for line in meminfo.read_text(encoding="utf-8", errors="ignore").splitlines():
                if line.startswith("MemTotal:"):
                    parts = line.split()
                    if len(parts) >= 2 and parts[1].isdigit():
                        return round(int(parts[1]) / (1024**2), 2)
    elif os_name == "Windows":
        out = _run_cmd(["powershell", "-NoProfile", "-Command", "(Get-CimInstance Win32_ComputerSystem).TotalPhysicalMemory"])
        if out and out.isdigit():
            return round(int(out) / (1024**3), 2)
    return 0.0


def _detect_gpu(os_name: str, arch: str, total_ram_gb: float) -> tuple[str, float | None, bool]:
    # Check NVIDIA discrete GPU first (Linux/Windows).
    nvidia = _run_cmd(["nvidia-smi", "--query-gpu=name,memory.total", "--format=csv,noheader,nounits"])
    if nvidia:
        first_line = nvidia.splitlines()[0]
        parts = [p.strip() for p in first_line.split(",")]
        if len(parts) >= 2:
            try:
                vram_gb = round(float(parts[1]) / 1024.0, 2)
                return parts[0], vram_gb, False
            except ValueError:
                pass

    # macOS Apple Silicon uses unified memory shared between CPU, GPU, OS, and Docker.
    if os_name == "Darwin" and arch.lower() in ("arm64", "aarch64"):
        brand = _run_cmd(["sysctl", "-n", "machdep.cpu.brand_string"]) or "Apple Silicon"
        return f"{brand} (Unified Memory)", total_ram_gb, True

    return "CPU only (no discrete GPU detected)", None, False


def detect_hardware() -> HardwareProfile:
    os_name = platform.system()
    arch = platform.machine()
    cpu_cores = os.cpu_count() or 1
    total_ram_gb = _detect_ram_gb(os_name)
    gpu_name, gpu_vram_gb, unified_memory = _detect_gpu(os_name, arch, total_ram_gb)
    docker_detected = (
        shutil.which("docker") is not None
        or pathlib.Path("/Applications/Docker.app").exists()
        or pathlib.Path("/var/run/docker.sock").exists()
    )
    return HardwareProfile(
        os_name=os_name,
        arch=arch,
        cpu_cores=cpu_cores,
        total_ram_gb=total_ram_gb,
        gpu_name=gpu_name,
        gpu_vram_gb=gpu_vram_gb,
        unified_memory=unified_memory,
        docker_detected=docker_detected,
    )


def calculate_memory_budget(
    hw: HardwareProfile,
    os_reserve_gb: float | None = None,
    docker_reserve_gb: float | None = None,
    include_docker: bool | None = None,
) -> MemoryBudget:
    """Compute safe memory budget for local Ollama models without starving OS or Docker."""
    if os_reserve_gb is None:
        if hw.total_ram_gb >= 24.0:
            os_reserve = 6.0
        elif hw.total_ram_gb >= 14.0:
            os_reserve = 4.0
        else:
            os_reserve = 2.5
    else:
        os_reserve = max(0.0, os_reserve_gb)

    use_docker = hw.docker_detected if include_docker is None else include_docker
    if docker_reserve_gb is not None:
        docker_reserve = max(0.0, docker_reserve_gb)
    elif use_docker:
        docker_reserve = 4.0 if hw.total_ram_gb >= 16.0 else 2.0
    else:
        docker_reserve = 0.0

    host_available = max(0.0, hw.total_ram_gb - os_reserve - docker_reserve)

    if hw.unified_memory:
        metal_cap = hw.total_ram_gb * 0.72
        safe_budget = round(min(host_available, metal_cap), 2)
        limiting = "unified memory (OS + Docker headroom)" if host_available <= metal_cap else "macOS Metal unified memory cap"
    elif hw.gpu_vram_gb is not None and hw.gpu_vram_gb > 0:
        vram_cap = hw.gpu_vram_gb * 0.85
        safe_budget = round(min(vram_cap, host_available), 2)
        limiting = "GPU VRAM" if vram_cap <= host_available else "host RAM (OS + Docker headroom)"
    else:
        safe_budget = round(host_available * 0.85, 2)
        limiting = "CPU RAM (OS + Docker headroom)"

    return MemoryBudget(
        total_ram_gb=hw.total_ram_gb,
        os_reserve_gb=round(os_reserve, 2),
        docker_reserve_gb=round(docker_reserve, 2),
        safe_model_budget_gb=max(0.0, safe_budget),
        limiting_factor=limiting,
    )


def parse_ollama_list_output(output: str) -> list[InstalledModel]:
    """Parse `ollama list` tabular output into InstalledModel entries."""
    models: list[InstalledModel] = []
    lines = [line for line in output.splitlines() if line.strip()]
    for line in lines:
        if line.upper().startswith("NAME"):
            continue
        columns = re.split(r"\s{2,}", line.strip())
        if not columns:
            continue
        name = columns[0].strip()
        size_gb = parse_size_to_gb(columns[2]) if len(columns) >= 3 else None
        modified = columns[3].strip() if len(columns) >= 4 else ""
        if name:
            models.append(InstalledModel(name=name, size_gb=size_gb, modified=modified))
    return models


def detect_installed_models() -> tuple[list[InstalledModel], str]:
    """Detect installed Ollama models via CLI first, then local API fallback."""
    cli_out = _run_cmd(["ollama", "list"], timeout=5.0)
    if cli_out is not None:
        return parse_ollama_list_output(cli_out), "ollama list"

    try:
        req = urllib.request.Request(OLLAMA_LOCAL_TAGS_URL, headers={"Accept": "application/json"})
        with urllib.request.urlopen(req, timeout=2.0) as resp:
            data = json.loads(resp.read().decode("utf-8"))
        models = [
            InstalledModel(
                name=str(item.get("name", "")),
                size_gb=round(int(item["size"]) / (1024**3), 2) if isinstance(item.get("size"), int) else None,
                modified=str(item.get("modified_at", "")),
            )
            for item in data.get("models", [])
            if item.get("name")
        ]
        return models, "local API (127.0.0.1:11434)"
    except (OSError, urllib.error.URLError, ValueError):
        return [], "unavailable (Ollama CLI/daemon not reachable)"


def check_online_library(timeout: float = 5.0) -> tuple[set[str], str]:
    """Best-effort fetch of public Ollama library slugs. Never raises on network failure."""
    try:
        req = urllib.request.Request(
            OLLAMA_LIBRARY_URL,
            headers={"User-Agent": "dev-factory-ollama-advisor/1.3"},
        )
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            html = resp.read().decode("utf-8", errors="ignore")
        slugs = set(re.findall(r'href="/library/([a-z0-9][a-z0-9._-]*)"', html))
        return slugs, f"checked ({len(slugs)} families visible on ollama.com/library)"
    except (OSError, urllib.error.URLError, ValueError):
        return set(), "offline (using built-in catalog)"


def load_catalog(catalog_path: str | None = None) -> list[ModelCandidate]:
    if not catalog_path:
        return list(DEFAULT_CATALOG)
    data = json.loads(pathlib.Path(catalog_path).read_text(encoding="utf-8"))
    return [
        ModelCandidate(
            name=str(item["name"]),
            family=str(item["family"]),
            params_b=float(item["params_b"]),
            download_gb=float(item["download_gb"]),
            use_case=str(item.get("use_case", "general")),
            quality_score=int(item["quality_score"]),
            released=str(item.get("released", "")),
            notes=str(item.get("notes", "")),
        )
        for item in data
    ]


def _normalize_model_name(name: str) -> str:
    cleaned = name.strip().lower()
    if ":" not in cleaned:
        return f"{cleaned}:latest"
    return cleaned


def recommend_models(
    budget: MemoryBudget,
    installed: list[InstalledModel],
    catalog: list[ModelCandidate],
    use_case: str = "general",
    online_slugs: set[str] | None = None,
) -> dict:
    """Compare installed models against catalog candidates within safe memory budget."""
    scoped = [c for c in catalog if use_case == "all" or c.use_case == use_case]
    fitting = [c for c in scoped if c.runtime_gb <= budget.safe_model_budget_gb]
    fitting.sort(key=lambda c: (c.quality_score, -c.runtime_gb), reverse=True)

    best = fitting[0] if fitting else None
    lighter = next((c for c in fitting[1:] if best and c.download_gb <= best.download_gb * 0.7), None)

    installed_norm = {_normalize_model_name(m.name): m for m in installed}
    catalog_by_name = {_normalize_model_name(c.name): c for c in catalog}

    over_budget_installed: list[str] = []
    for m in installed:
        est_runtime = round(m.size_gb * RUNTIME_OVERHEAD_FACTOR, 2) if m.size_gb is not None else None
        if est_runtime is None and _normalize_model_name(m.name) in catalog_by_name:
            est_runtime = catalog_by_name[_normalize_model_name(m.name)].runtime_gb
        if est_runtime is not None and est_runtime > budget.safe_model_budget_gb:
            over_budget_installed.append(m.name)

    if best is None:
        status = "insufficient_memory"
        summary = (
            f"Safe model budget ({budget.safe_model_budget_gb:.1f} GB) is below the smallest "
            f"recommended {use_case} model. Free up RAM or reduce Docker memory before running local models."
        )
    elif _normalize_model_name(best.name) in installed_norm:
        status = "up_to_date"
        summary = (
            f"{best.name} is already installed and is the best balanced {use_case} model "
            f"for your safe {budget.safe_model_budget_gb:.1f} GB budget."
        )
    elif not installed:
        status = "install_recommended"
        summary = (
            f"No local Ollama models detected. Install {best.name} (~{best.download_gb:.1f} GB download, "
            f"~{best.runtime_gb:.1f} GB runtime) for the best balance within your {budget.safe_model_budget_gb:.1f} GB budget."
        )
    elif over_budget_installed:
        status = "downsize_recommended"
        summary = (
            f"Installed model(s) {', '.join(over_budget_installed)} exceed your safe {budget.safe_model_budget_gb:.1f} GB "
            f"OS+Docker budget. Switch to {best.name} (~{best.runtime_gb:.1f} GB runtime) for stable performance."
        )
    else:
        status = "upgrade_available"
        installed_names = ", ".join(m.name for m in installed)
        summary = (
            f"Found installed model(s): {installed_names}. You can safely upgrade to {best.name} "
            f"(~{best.download_gb:.1f} GB download, ~{best.runtime_gb:.1f} GB runtime) within your "
            f"{budget.safe_model_budget_gb:.1f} GB budget."
        )

    online_verified = bool(best and online_slugs and best.family in online_slugs)

    return {
        "status": status,
        "use_case": use_case,
        "summary": summary,
        "recommended": asdict(best) | {"runtime_gb": best.runtime_gb, "online_verified": online_verified} if best else None,
        "lighter_alternative": (
            asdict(lighter) | {"runtime_gb": lighter.runtime_gb} if lighter else None
        ),
        "over_budget_installed": over_budget_installed,
        "pull_command": f"ollama pull {best.name}" if best and status != "up_to_date" else None,
    }


def format_human_report(
    hw: HardwareProfile,
    budget: MemoryBudget,
    installed: list[InstalledModel],
    installed_source: str,
    online_status: str,
    rec: dict,
) -> str:
    lines = [
        "Ollama Local-Model Advisor",
        "==========================",
        f"Host: {hw.os_name} ({hw.arch}), {hw.cpu_cores} CPU cores, {hw.total_ram_gb:.1f} GB RAM",
        f"Accelerator: {hw.gpu_name}",
        (
            f"Safe Model Budget: {budget.safe_model_budget_gb:.1f} GB "
            f"(reserved {budget.os_reserve_gb:.1f} GB OS + {budget.docker_reserve_gb:.1f} GB Docker; "
            f"limited by {budget.limiting_factor})"
        ),
        f"Catalog Check: {online_status}",
        "",
        f"Installed Models ({installed_source}):",
    ]
    if installed:
        for m in installed:
            size_txt = f"{m.size_gb:.1f} GB" if m.size_gb is not None else "size unknown"
            lines.append(f"  - {m.name} ({size_txt})")
    else:
        lines.append("  - None detected")

    lines.extend(["", f"Recommendation ({rec['use_case']}): {rec['status']}", f"  {rec['summary']}"])
    if rec["recommended"]:
        r = rec["recommended"]
        lines.append(
            f"  Best balanced: {r['name']} — {r['download_gb']:.1f} GB download, "
            f"~{r['runtime_gb']:.1f} GB runtime ({r['notes']})"
        )
    if rec["lighter_alternative"]:
        alt = rec["lighter_alternative"]
        lines.append(
            f"  Lighter option: {alt['name']} — {alt['download_gb']:.1f} GB download, "
            f"~{alt['runtime_gb']:.1f} GB runtime"
        )
    if rec["pull_command"]:
        lines.append(f"  Next step: {rec['pull_command']}")
    return "\n".join(lines)


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Recommend the best balanced local Ollama model for this machine's hardware and OS/Docker headroom."
    )
    parser.add_argument("--use-case", choices=("general", "coding", "reasoning", "all"), default="general")
    parser.add_argument("--os-reserve-gb", type=float, default=None, help="Memory reserved for the OS (GiB).")
    parser.add_argument("--docker-reserve-gb", type=float, default=None, help="Memory reserved for Docker containers (GiB).")
    parser.add_argument("--no-docker", action="store_true", help="Do not reserve extra memory for Docker.")
    parser.add_argument("--offline", action="store_true", help="Skip online check against ollama.com/library.")
    parser.add_argument("--catalog", type=str, default=None, help="Optional JSON catalog file path.")
    parser.add_argument(
        "--installed",
        type=str,
        default=None,
        help="Comma-separated installed model names to override local Ollama detection (e.g. 'qwen3:14b').",
    )
    parser.add_argument("--json", action="store_true", help="Print machine-readable JSON output.")
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    hw = detect_hardware()
    budget = calculate_memory_budget(
        hw,
        os_reserve_gb=args.os_reserve_gb,
        docker_reserve_gb=0.0 if args.no_docker else args.docker_reserve_gb,
        include_docker=False if args.no_docker else None,
    )

    if args.installed is not None:
        names = [n.strip() for n in args.installed.split(",") if n.strip()]
        installed = [InstalledModel(name=n, size_gb=None) for n in names]
        installed_source = "CLI override (--installed)"
    else:
        installed, installed_source = detect_installed_models()

    if args.offline:
        online_slugs, online_status = set(), "offline (--offline flag)"
    else:
        online_slugs, online_status = check_online_library()

    catalog = load_catalog(args.catalog)
    rec = recommend_models(budget, installed, catalog, use_case=args.use_case, online_slugs=online_slugs)

    if args.json:
        payload = {
            "hardware": asdict(hw),
            "memory_budget": asdict(budget),
            "installed_source": installed_source,
            "installed_models": [asdict(m) for m in installed],
            "online_status": online_status,
            "recommendation": rec,
        }
        print(json.dumps(payload, indent=2))
    else:
        print(format_human_report(hw, budget, installed, installed_source, online_status, rec))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
