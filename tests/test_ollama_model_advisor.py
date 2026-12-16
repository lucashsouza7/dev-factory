import json
import pathlib
import sys
import unittest

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "scripts"))
import ollama_model_advisor as advisor


class OllamaModelAdvisorTests(unittest.TestCase):
    def test_parse_size_to_gb(self) -> None:
        self.assertEqual(advisor.parse_size_to_gb("9.3 GB"), 9.3)
        self.assertEqual(advisor.parse_size_to_gb("512 MB"), 0.5)
        self.assertEqual(advisor.parse_size_to_gb("1.5 TB"), 1536.0)
        self.assertIsNone(advisor.parse_size_to_gb("unknown"))

    def test_parse_ollama_list_output(self) -> None:
        sample = (
            "NAME              ID              SIZE      MODIFIED\n"
            "qwen3:14b         abc123def456    9.3 GB    2 days ago\n"
            "qwen2.5-coder:7b  def456abc123    4.7 GB    1 week ago\n"
        )
        models = advisor.parse_ollama_list_output(sample)
        self.assertEqual(len(models), 2)
        self.assertEqual(models[0].name, "qwen3:14b")
        self.assertEqual(models[0].size_gb, 9.3)
        self.assertEqual(models[1].name, "qwen2.5-coder:7b")
        self.assertEqual(models[1].size_gb, 4.7)

    def test_apple_silicon_24gb_with_docker_recommends_qwen3_14b(self) -> None:
        hw = advisor.HardwareProfile(
            os_name="Darwin",
            arch="arm64",
            cpu_cores=12,
            total_ram_gb=24.0,
            gpu_name="Apple M4 Pro (Unified Memory)",
            gpu_vram_gb=24.0,
            unified_memory=True,
            docker_detected=True,
        )
        # 24 - 6 (OS) - 4 (Docker) = 14.0 GB safe budget; qwen3:14b runtime is ~11.62 GB.
        budget = advisor.calculate_memory_budget(hw)
        self.assertEqual(budget.os_reserve_gb, 6.0)
        self.assertEqual(budget.docker_reserve_gb, 4.0)
        self.assertEqual(budget.safe_model_budget_gb, 14.0)

        rec = advisor.recommend_models(
            budget,
            installed=[advisor.InstalledModel(name="qwen3:8b", size_gb=5.2)],
            catalog=list(advisor.DEFAULT_CATALOG),
            use_case="general",
        )
        self.assertEqual(rec["status"], "upgrade_available")
        self.assertEqual(rec["recommended"]["name"], "qwen3:14b")
        self.assertEqual(rec["pull_command"], "ollama pull qwen3:14b")

    def test_qwen3_14b_already_optimal_on_24gb_host(self) -> None:
        hw = advisor.HardwareProfile(
            os_name="Darwin",
            arch="arm64",
            cpu_cores=12,
            total_ram_gb=24.0,
            gpu_name="Apple M4 Pro (Unified Memory)",
            gpu_vram_gb=24.0,
            unified_memory=True,
            docker_detected=True,
        )
        budget = advisor.calculate_memory_budget(hw)
        rec = advisor.recommend_models(
            budget,
            installed=[advisor.InstalledModel(name="qwen3:14b", size_gb=9.3)],
            catalog=list(advisor.DEFAULT_CATALOG),
            use_case="general",
        )
        self.assertEqual(rec["status"], "up_to_date")
        self.assertEqual(rec["recommended"]["name"], "qwen3:14b")
        self.assertIsNone(rec["pull_command"])

    def test_downsize_recommended_when_installed_exceeds_safe_budget(self) -> None:
        hw = advisor.HardwareProfile(
            os_name="Linux",
            arch="x86_64",
            cpu_cores=8,
            total_ram_gb=16.0,
            gpu_name="NVIDIA RTX 3060",
            gpu_vram_gb=12.0,
            unified_memory=False,
            docker_detected=True,
        )
        # Host headroom = 16 - 4 - 4 = 8.0 GB; VRAM cap = 10.2 GB -> safe budget = 8.0 GB.
        budget = advisor.calculate_memory_budget(hw)
        self.assertEqual(budget.safe_model_budget_gb, 8.0)

        rec = advisor.recommend_models(
            budget,
            installed=[advisor.InstalledModel(name="qwen3:14b", size_gb=9.3)],
            catalog=list(advisor.DEFAULT_CATALOG),
            use_case="general",
        )
        self.assertEqual(rec["status"], "downsize_recommended")
        self.assertIn("qwen3:14b", rec["over_budget_installed"])
        self.assertEqual(rec["recommended"]["name"], "qwen3:8b")

    def test_high_ram_host_upgrades_from_qwen3_14b_to_30b_or_32b(self) -> None:
        hw = advisor.HardwareProfile(
            os_name="Darwin",
            arch="arm64",
            cpu_cores=16,
            total_ram_gb=48.0,
            gpu_name="Apple M4 Max (Unified Memory)",
            gpu_vram_gb=48.0,
            unified_memory=True,
            docker_detected=True,
        )
        budget = advisor.calculate_memory_budget(hw)
        rec = advisor.recommend_models(
            budget,
            installed=[advisor.InstalledModel(name="qwen3:14b", size_gb=9.3)],
            catalog=list(advisor.DEFAULT_CATALOG),
            use_case="general",
        )
        self.assertEqual(rec["status"], "upgrade_available")
        self.assertEqual(rec["recommended"]["name"], "qwen3:32b")

    def test_cli_json_output_offline_with_override(self) -> None:
        import io
        from contextlib import redirect_stdout

        buf = io.StringIO()
        with redirect_stdout(buf):
            code = advisor.main(["--offline", "--installed", "qwen3:14b", "--json"])
        self.assertEqual(code, 0)
        payload = json.loads(buf.getvalue())
        self.assertIn("hardware", payload)
        self.assertIn("memory_budget", payload)
        self.assertIn("recommendation", payload)
        self.assertEqual(payload["installed_models"][0]["name"], "qwen3:14b")


if __name__ == "__main__":
    unittest.main()
