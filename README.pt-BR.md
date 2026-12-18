[English](./README.md) | [Português](./README.pt-BR.md)

# Dev Factory

![Versão](https://img.shields.io/badge/version-2.1.0-0F172A)
![Licença: MIT](https://img.shields.io/badge/License-MIT-15803D)
![Python: 3.9+ stdlib](https://img.shields.io/badge/Python-3.9%2B%20stdlib-2563EB)
![CI: GitHub Actions](https://img.shields.io/badge/CI-GitHub%20Actions-2088FF)
![SO: macOS | Linux | Windows](https://img.shields.io/badge/OS-macOS%20%7C%20Linux%20%7C%20Windows-475569)

O Dev Factory é um plugin zero-dependência para o Antigravity que organiza o desenvolvimento de software assistido por IA em 8 etapas com portões de qualidade (`00` a `07`). Ele substitui prompts soltos por contratos compartilhados, verificações automatizadas, baixo consumo de tokens e controle humano sobre priorização, aceite funcional e merge de Pull Requests.

## Por que ele existe

Agentes de código geram alterações rápido, mas sem travas claras eles escapam do escopo, criam interfaces genéricas, quebram fluxos antigos, escrevem textos artificiais ou rodam comandos Git arriscados. O Dev Factory resolve isso separando a memória técnica interna dos textos voltados a humanos, sincronizando subagentes por contratos de sprint e aplicando travas locais e CI no GitHub Actions antes de qualquer merge.

## Visão Geral do Fluxo

![Ciclo de Vida em 8 Etapas do Dev Factory](./docs/assets/workflow-pipeline.svg)

| Etapa | Finalidade | Saída Principal | Portão Humano |
| :--- | :--- | :--- | :---: |
| **00 Bootstrap** | Checagem opcional Grill-Me, memória do projeto, `DESIGN.md`, `REGRESSION_MATRIX.md`, CI e READMEs bilíngues | `docs/ai-context/*`, `.github/workflows/ci.yml` | Próxima: Etapa 01 |
| **01 Intake e Backlog** | Preflight automático de Git/PR, comitê de 5 áreas (Produto, Eng, Seg, UX/UI, Legal) e análise de conflitos | `01_SCOPE.md`, `BACKLOG.md` atualizado | **Checkpoint #1** |
| **02 Contratos e Design** | Auditoria de camadas/CI/Ollama, impacto de regressão, `DESIGN.md` multiplataforma, protótipos interativos (`ui-prototyper`), contratos de API/i18n/AppSec/Legal | `02_CONTRACT_AND_SECURITY.md`, `DESIGN.md`, `02_PROTOTYPE_REVIEW.md` | **Checkpoint #1.5 (Protótipo)** |
| **03 Build Multiagente** | Confirma protótipo aprovado, branch via preflight, Infra/Backend/Frontend no contrato e protótipo, regressão cumulativa completa e QA de i18n | `03_HANDOFF_*.md`, seção QA do `04_REPORT` | Automático |
| **04 Quality Gates** | AppSec + gatilhos legais + Spec Diff (`4.1`), `humanizer_lint.py` + locale/i18n (`4.2`), conformidade visual e de protótipo UX/UI (`4.3`) | `04_QA_AND_SECURITY_REPORT.md` (100% PASS) | Automático |
| **05 HITL Guiado e Retro** | Início e logs em 1 comando, smoke check de fluxos antigos, troca de idioma ao vivo, correção Red-Green e lições aprendidas | `05_HITL_TEST_GUIDE.md`, `LESSONS_LEARNED.md` | **Checkpoint #2** |
| **06 Engenharia de Contexto** | Auditoria do diff final pós-HITL, arquivamento do protótipo vencedor em `docs/ai-context/prototypes/`, paridade 1:1 `DELIVERIES.md`/`REGRESSION_MATRIX.md`, READMEs bilíngues | `docs/ai-context/*` e `README*.md` sincronizados | Automático |
| **07 Git, PR e CI** | Commits atômicos em inglês (Conventional Commits), sync com `main`, abertura automática do PR e espera por CI 100% verde | PR aberto no GitHub com checks verdes | **Checkpoint #3 (Merge)** |

Duas trilhas auxiliares complementam o fluxo principal:
- **Fast-Track Hotfix (`skills/fast-track-hotfix`):** Trilha rápida para bugs urgentes com branch `fix/` criada via preflight, teste de regressão Red-Green antes da correção, trava de 3 tentativas na causa raiz, HITL enxuto e abertura automática de PR.
- **Especialistas sob Demanda:** Você pode chamar `ui-prototyping` (protótipos HTML interativos multiplataforma antes de codar), `legal-compliance` (licenças SPDX, IP, LGPD/GDPR, Termos de Uso), `ollama-model-advisor` (cálculo de RAM/VRAM com folga para SO e Docker) ou `archify-diagrams` (diagramas SVG/PNG com fallback para Mermaid) a qualquer momento fora de uma sprint.

## Arquitetura Multiagente e Travas

![Arquitetura Multiagente Sincronizada por Contratos e Travas](./docs/assets/multi-agent-architecture.svg)

| Componente | Responsabilidade |
| :--- | :--- |
| `rules/AGENTS.md` | Leis globais: código e docs técnicos em inglês, política zero-custo/open-source, preflight automático de Git/PR, merge exclusivo do humano, Scope Guard, evidência real antes de concluir, trava de 3 tentativas e correção Red-Green. |
| `agents/` (7 subagentes) | `ui-prototyper` (protótipos HTML clicáveis antes de codar), `backend-engineer`, `frontend-engineer`, `ux-ui-designer` (`DESIGN.md` multiplataforma), `qa-integrator` (`REGRESSION_MATRIX.md` cumulativa e paridade i18n), `security-auditor` e `legal-compliance` sob demanda. |
| `hooks.json` + `scripts/secret_and_merge_guard.py` | Trava local (`PreToolUse`) que bloqueia `gh pr merge`, `gh pr review --approve`, `git push` direto na `main`/`master`, `git push --force`/`-f`/`--mirror`, `.env`/chaves privadas no stage e 9 padrões de segredos. |
| `scripts/github_pr_helper.py` | CLI em Python stdlib para `preflight` (fetch, checagem de PRs abertos, fast-forward seguro e criação de branch), `create-pr` e `wait-checks` via `GH_TOKEN`, `GITHUB_TOKEN` ou credenciais Git locais. |
| `scripts/humanizer_lint.py` | Linter determinístico zero-dependência (EN e PT-BR) que bloqueia clichês de IA, contrastes artificiais, excesso de travessões, listas mecânicas em negrito e excesso de emojis antes do HITL, README e PR. |
| `scripts/ollama_model_advisor.py` | Analisa hardware e folga de memória para SO e Docker para recomendar modelos locais balanceados no Ollama (`general`, `coding`, `reasoning`). |

## Pré-requisitos

- **Antigravity** (com pasta global de plugins em `~/.gemini/config/plugins/` no macOS/Linux ou `%USERPROFILE%\.gemini\config\plugins\` no Windows).
- **Git** e **Python 3.9+** (apenas biblioteca padrão; nenhum `pip install` necessário).
- **Autenticação no GitHub** (`gh` CLI, `GH_TOKEN`/`GITHUB_TOKEN` ou gerenciador de credenciais do Git) para `preflight`, `create-pr` e `wait-checks` automáticos.
- **Opcional:** **Node.js 18+** caso queira instalar o `tt-a1i/archify` (`npx -y skills@latest add tt-a1i/archify`) para gerar diagramas HTML/SVG interativos. Sem Node.js, a skill `archify-diagrams` usa Mermaid nativo do GitHub automaticamente.

## Instalação (macOS, Linux e Windows)

Clone o repositório em uma pasta da sua máquina e vincule (ou copie) para a pasta global de plugins do Antigravity. Substitua `<repo-url>` pela URL deste repositório (ou do seu fork).

### macOS e Linux

```bash
git clone <repo-url> ~/dev-factory
mkdir -p ~/.gemini/config/plugins
ln -s ~/dev-factory ~/.gemini/config/plugins/dev-factory
```

Para atualizar depois no macOS ou Linux:

```bash
git -C ~/.gemini/config/plugins/dev-factory pull
```

### Windows (PowerShell)

Opção A: Criar uma junção de diretório (não exige permissão de Administrador no Windows 10/11):

```powershell
git clone <repo-url> "$HOME\dev-factory"
New-Item -ItemType Directory -Force -Path "$HOME\.gemini\config\plugins" | Out-Null
New-Item -ItemType Junction -Path "$HOME\.gemini\config\plugins\dev-factory" -Target "$HOME\dev-factory"
```

Opção B: Se o ambiente bloquear junções ou symlinks, clone diretamente na pasta de plugins:

```powershell
New-Item -ItemType Directory -Force -Path "$HOME\.gemini\config\plugins" | Out-Null
git clone <repo-url> "$HOME\.gemini\config\plugins\dev-factory"
```

Para atualizar depois no Windows:

```powershell
git -C "$HOME\.gemini\config\plugins\dev-factory" pull
```

*(Observação para Windows: se `python3` não estiver no `PATH`, substitua `python3` por `python` ou `py -3` ao rodar os scripts manualmente.)*

## Início Rápido: Comandos do Dia a Dia

Com o plugin instalado, abra qualquer projeto no Antigravity e use pedidos diretos:

| Objetivo | Exemplo de Comando |
| :--- | :--- |
| Inicializar um projeto novo | `"Rode o Stage 00 (Bootstrap) para este projeto usando a especificação em anexo"` |
| Priorizar demandas e montar sprint | `"Rode o Stage 01 (Intake & Backlog) para revisar estas demandas e o AI_PROPOSALS.md"` |
| Desenvolver a próxima sprint aprovada | `"Inicie a próxima sprint aprovada do BACKLOG.md seguindo as etapas do Dev Factory"` |
| Corrigir um bug urgente | `"Rode o Fast-Track Hotfix para corrigir a exportação de CSV quebrada"` |
| Prototipar telas interativas antes de codar | `"Rode o ui-prototyping para criar protótipos interativos multiplataforma antes de ir ao código"` |
| Revisão jurídica manual | `"Rode uma revisão de Legal & Compliance nesta feature e nas nossas dependências"` |
| Escolher modelo local no Ollama | `"Rode o ollama-model-advisor para modelos de programação nesta máquina"` |
| Gerar diagrama de arquitetura | `"Use o archify-diagrams para gerar um diagrama de arquitetura para o README.md"` |

## Configuração e Scripts Auxiliares

Todos os scripts rodam localmente, sem bibliotecas externas e sem telemetria:

| Script / Arquivo | Flags / Variáveis Principais | Finalidade |
| :--- | :--- | :--- |
| `scripts/github_pr_helper.py` | `preflight [--create-branch <nome>]`, `create-pr`, `wait-checks`; lê `GH_TOKEN`, `GITHUB_TOKEN` ou `git credential fill` | Automatiza checagem de PRs abertos, atualização segura da `main`, criação de branch, abertura de PR e acompanhamento do CI. |
| `scripts/humanizer_lint.py` | `<arquivos...> [--max-bold-list-run 3] [--max-em-dashes 3] [--json]` | Portão determinístico (EN e PT-BR) que bloqueia clichês de IA em READMEs, backlog e descrições de PR. |
| `scripts/ollama_model_advisor.py` | `[--use-case general\|coding\|reasoning\|all] [--no-docker] [--offline] [--json]` | Recomenda modelos locais no Ollama respeitando RAM/VRAM e folga de SO + Docker. |
| `scripts/secret_and_merge_guard.py` | Configurado automaticamente no `hooks.json` (`PreToolUse`) | Bloqueia merges/aprovações de PR, pushes diretos na `main`/`master`, `--force`/`-f` e segredos no stage. |

## Estrutura do Projeto

```text
dev-factory/
├── plugin.json                  # Manifesto do plugin Antigravity (v2.1.0)
├── hooks.json                   # Vínculo da trava local PreToolUse (segredos e merge)
├── rules/AGENTS.md              # Leis globais de operação e mapa do ciclo de vida
├── skills/                      # 15 skills sob demanda (Etapas 00-07, Fast-Track, Prototipação, Legal, Humanizer, Archify, Minimalism, Ollama)
├── agents/                      # 7 subagentes especializados (Prototyper, Backend, Frontend, UX/UI, QA, Security, Legal)
├── scripts/                     # CLIs e travas em Python 3 stdlib (zero dependências)
├── tests/                       # Suíte cumulativa de testes unitários (unittest)
├── templates/                   # Templates reutilizáveis de contexto, sprint e READMEs bilíngues
├── docs/
│   ├── ai-context/              # Memória viva do próprio Dev Factory (PRODUCT, ARCHITECTURE, SECURITY, REGRESSION_MATRIX, BACKLOG, DELIVERIES, LESSONS_LEARNED)
│   └── assets/                  # Diagramas vetoriais SVG prontos para GitHub e LinkedIn
├── .github/workflows/ci.yml     # CI gratuito: manifesto, anti-leak, humanizer lint, integridade de links, testes e Gitleaks
├── LICENSE                      # Licença MIT oficial (Copyright (c) 2026 Lucas Souza)
├── LEGAL_NOTICE.pt-BR.md        # Aviso legal bilíngue, responsabilidade de IA e privacidade (LGPD/GDPR)
├── CONTRIBUTING.md              # Governança maintainer-driven e guia de validação em forks
├── SECURITY.md                  # Política de reporte responsável de vulnerabilidades
└── THIRD_PARTY_NOTICES.md       # Créditos e atribuições open-source
```

## Testes e Validação Local

Execute a mesma suíte cumulativa validada no GitHub Actions CI:

```bash
# 1. Suíte cumulativa de testes unitários
python3 -m unittest discover -s tests -v

# 2. Linter automatizado do Humanizer nos textos voltados a humanos
python3 scripts/humanizer_lint.py README.md README.pt-BR.md docs/ai-context/BACKLOG.md templates/README.md templates/README.pt-BR.md

# 3. Validação de sintaxe Python
python3 -m py_compile scripts/*.py tests/*.py
```

No Windows PowerShell, use `python` (ou `py -3`) no lugar de `python3` se necessário.

## Governança, Privacidade e Aviso Legal

- **Licença:** Distribuído sob a [Licença MIT](./LICENSE) (`Copyright (c) 2026 Lucas Souza`).
- **Isenções e Privacidade (LGPD e GDPR):** Executa 100% localmente, sem coleta de telemetria ou dados pessoais. Leia [LEGAL_NOTICE.pt-BR.md](./LEGAL_NOTICE.pt-BR.md) ([English version](./LEGAL_NOTICE.md)) para detalhes sobre ausência de garantia/vínculo de consumo, responsabilidade por execuções assistidas por IA e limites do checklist legal.
- **Governança do Repositório:** Uso e fork livres sob a Licença MIT; a evolução e os merges no repositório oficial são exclusivos do autor (consulte [CONTRIBUTING.md](./CONTRIBUTING.md), [SECURITY.md](./SECURITY.md) e [THIRD_PARTY_NOTICES.md](./THIRD_PARTY_NOTICES.md)).
