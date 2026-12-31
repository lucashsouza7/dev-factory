[English](./CHANGELOG.md) | [Português](./CHANGELOG.pt-BR.md)

# Histórico de Versões

Todas as mudanças relevantes do `Dev Factory` são documentadas neste arquivo. O formato segue o padrão [Keep a Changelog](https://keepachangelog.com/pt-BR/1.1.0/) e o versionamento segue o [Semantic Versioning](https://semver.org/lang/pt-BR/spec/v2.0.0.html).

## [v1.3.0] - 2026-12-31
### Segurança
- Evoluído o `scripts/svg_layout_lint.py` para sinalizar handlers XSS inline em SVGs (`onload=`, `onerror=`, `onclick=` e qualquer atributo `on*=`) e URIs `data:text/html` junto das checagens de `<script>` e `javascript:`, com testes unitários (`DF-003b`).
- Substituído o caminho fixo `/tmp/release_notes.md` em `scripts/release_notes_helper.py`, `.github/workflows/release.yml` e `templates/github/workflows/release.yml` por resolução multi-SO usando `RUNNER_TEMP` e `tempfile.gettempdir()` (`DF-003c`).

### Adicionado
- Endurecido o `wait_for_checks()` em `scripts/github_pr_helper.py` com paginação `per_page=100` em check-runs, suporte a Commit Status legado (`/commits/{sha}/status`) via `evaluate_combined_checks()` e estabilização de registro de workflows (`--stabilization-polls`, padrão `2`), com testes unitários determinísticos (`DF-003a`).
- Adicionados os campos públicos padrão do manifesto Antigravity (`author`, `homepage`, `repository`) em `plugin.json` (`DF-003d`).

### Alterado
- Evoluídas as checagens geométricas do `scripts/svg_layout_lint.py` para detectar transbordamento na borda esquerda e vertical de containers e acumular deslocamentos de grupos `<g transform="translate(x, y)">` aninhados (`DF-003b`).
- Endurecidos `scripts/release_notes_helper.py` e `templates/github/workflows/release.yml` para validar exclusivamente a seção dedicada `## Recent Releases` e `## Versões Recentes` nos dois READMEs (aplicando o limite exato de 3 versões) e ler versões em `[project]` ou `[package]` de `pyproject.toml` e `Cargo.toml` usando `tomllib` com fallback consciente de seção para Python 3.9/3.10 (`DF-003c`).

## [v1.2.0] - 2026-12-31
### Adicionado
- Adicionado um checklist gratuito de segurança do GitHub para repositórios públicos em `skills/stage-00-bootstrap/SKILL.md`, `templates/ai-context/SECURITY.md` e `docs/ai-context/SECURITY.md`, cobrindo ruleset `Protect main`, aprovação para forks externos, token padrão somente leitura, imutabilidade de releases, Private Vulnerability Reporting, Dependency Graph, alertas Dependabot/Malware, Secret Protection e Push Protection (`DF-002d`).
- Adicionado `.github/dependabot.yml` semanal agrupado para atualizações de `github-actions` e o template reutilizável `templates/github/dependabot.yml`, integrado ao `stage-00-bootstrap` e validado em `.github/workflows/ci.yml` (`DF-002e`).
- Incorporado o portão obrigatório de verificação de desvio e sincronização de configurações do repositório GitHub (`PUBLIC` e `PRIVATE`) nas Etapas 02.1, 04.1 (`security-auditor`), 07 (antes do Checkpoint #3) e nos templates de sprint para avisar o PO quando jobs de CI, visibilidade, pacotes GHCR ou permissões exigirem ajuste (`DF-002f`).
- Adicionada auditoria gratuita/open-source de dependências não utilizadas (`deptry` ou auditoria de imports em Python, `knip`/`depcheck` em Node/TS, `go mod tidy -diff` em Go e `cargo-machete` em Rust) na Etapa 04.1 (`security-auditor`), no `qa-integrator` e em `templates/sprint/04_QA_AND_SECURITY_REPORT.md` (`DF-002g`).

### Alterado
- Atualizados `skills/fast-track-hotfix/SKILL.md` (Passo 1), `skills/stage-04-quality-gates/SKILL.md` (Etapas 4.1 e 4.3), `agents/security-auditor.md` (Fase 1) e `agents/ux-ui-designer.md` para exigir a leitura de `docs/ai-context/LESSONS_LEARNED.md` antes de corrigir bugs, auditar segurança, projetar interfaces ou executar a revisão visual em 9 passagens (`DF-002a`, `DF-002b`, `DF-002c`).
- Evoluídos `docs/ai-context/AI_PROPOSALS.md` e `templates/ai-context/AI_PROPOSALS.md` para um livro-razão de rastreabilidade com duas seções (Propostas Abertas e Propostas Concluídas/Resolvidas com status e data de merge).

## [v1.1.0] - 2026-12-31
### Segurança
- Endurecido o `scripts/secret_and_merge_guard.py` para macOS, Linux e Windows (`DF-001a`, `DF-001b`): inspeciona arquivos citados em `git add && git commit` encadeados e alterações rastreadas em `git commit -a`, normaliza barras invertidas no Windows (`config\.env`), reconhece `git.exe` e `gh.exe`, resolve `cd` (POSIX), `cd /d` (Windows) e `Set-Location` (PowerShell), bloqueia `git push --all` e chamadas `gh api` de merge/aprovação de PR, e evita fail-open em comandos `git`/`gh` com aspas malformadas.
- Tornada a execução Python do `hooks.json` resiliente em macOS, Linux e Windows (`python3` -> `python` -> `py -3`) para que a ausência de `python3` ou o stub da Microsoft Store nunca desative a trava local silenciosamente (`DF-001c`).
- Expandido o `scripts/git_privacy_hygiene.py` (`DF-001d`, `DF-001e`) para auditar arquivos `.tsx`, `.jsx`, `.mjs`, `.cjs`, `.sql`, `.go`, `.rs`, `.java`, `.kt`, `.rb`, `.php`, `.vue`, `.svelte`, `.xml`, `.csv`, `.tf`, `.example`, `.sample` e `.conf`, detectar caminhos `C:/Users/...` e `C:\\Users\\...` escapados em JSON, e auditar/higienizar metadados `author` e `committer` em `audit --include-history` e `rewrite-history`.
- Atualizada a tabela `Supported Versions` em `SECURITY.md` de `2.x` para a linha pública ativa `1.x` (`v1.0.x`) (`DF-001f`).

### Adicionado
- Adicionada matriz gratuita de testes unitários em 3 sistemas operacionais (`ubuntu-latest`, `macos-latest`, `windows-latest`) no `.github/workflows/ci.yml` e orientação de comandos multi-SO em `rules/AGENTS.md` (`DF-001c`).
- Adotada a governança por sprints em `docs/ai-context/*`, `.github/PULL_REQUEST_TEMPLATE.md` e nos templates reutilizáveis `templates/ai-context/*` e `templates/sprint/01_SCOPE.md` (`DF-001h`): `BACKLOG.md` agrupado por sprints (IDs `DF-<sprint><letra>`, status em MAIÚSCULAS, histórico reverso com data de merge), coluna `Sprint / Release` em `DELIVERIES.md`, `LESSONS_LEARNED.md` mais recente no topo e regras de manutenção em `REGRESSION_MATRIX.md`.

### Alterado
- Auditados `README.md`, `README.pt-BR.md` e os dois diagramas SVG (`docs/assets/workflow-pipeline.svg` e `docs/assets/multi-agent-architecture.svg`) (`DF-001g`): documentado o `scripts/svg_layout_lint.py` nas seções de arquitetura, CLIs e testes, substituído o placeholder `<repo-url>` pela URL pública real e badge do CI, sincronizadas as tabelas EN/PT-BR e validados ambos os SVGs com `svg_layout_lint.py` e inspeção Visual Eyes em PNG.

## [v1.0.1] - 2026-12-29
### Corrigido
- Corrigido o corte/transbordamento de texto no card `FAST-TRACK` em `docs/assets/workflow-pipeline.svg`, ajustando largura e espaçamento para que `FAST-TRACK` e `ON-DEMAND` fiquem sem colisão de bordas.

### Adicionado
- Adicionado o linter zero-dependência `scripts/svg_layout_lint.py` (com testes unitários em `tests/test_svg_layout_lint.py`) integrado ao `.github/workflows/ci.yml` para detectar automaticamente transbordamento de texto em containers e canvas de SVGs além das checagens XML/XSS.
- Instituída a regra permanente de verificação visual ("Visual Eyes") em `skills/archify-diagrams/SKILL.md`, `skills/stage-04-quality-gates/SKILL.md`, `agents/ux-ui-designer.md`, `docs/ai-context/ARCHITECTURE.md` e `docs/ai-context/LESSONS_LEARNED.md`, exigindo renderização para PNG/screenshot e inspeção visual via `read_file` somada ao linter antes de aprovar SVGs ou interfaces.

## [v1.0.0] - 2026-12-29
### Adicionado
- Primeira versão pública estável do `Dev Factory`, consolidando o ciclo completo em 8 etapas (`00` a `07`), 8 subagentes sincronizados por contrato, 17 skills sob demanda, guardrails locais em `hooks.json`, endurecimento para repositórios públicos e gestão de releases bilíngue.
- Adicionada a skill `skills/knowledge-discovery/SKILL.md` (`DF-017`) para descoberta segura sob demanda de pacotes em `skills.sh` (atrás dos portões `DF-015` contra prompt injection e `DF-007` de licença SPDX), listas curadas `awesome-*` e APIs gratuitas em `public-apis/public-apis` (com checagem de Termos de Uso).
- Adicionados Project Priority Drivers em `templates/ai-context/ARCHITECTURE.md`, matrizes de decisão arquitetural multicaminho na Etapa 02, TDD opcional para domínios críticos e handoffs compactos entre sessões com `templates/sprint/SESSION_HANDOFF.md` (`DF-017`).
- Adicionada busca opcional de documentação viva via `upstash/context7` com fallback automático para busca web, disciplina concisa de saída e scratch-logs nos subagentes (100% MIT, zero código ELv2) e o passo Hindsight `Reflect` na Etapa 06 para consolidar lições recorrentes em invariantes arquiteturais permanentes (`DF-018`).
- Documentado o `QwinkleTee/fastsh` como aceleração opcional de shell no Windows em `README.md`, `README.pt-BR.md` e Etapa 02.1, incluindo verificação obrigatória de checksum SHA-256 e aviso para manter `git` e `gh` roteados pelo `hooks.json` (`DF-020`).

### Alterado
- Evoluídos `agents/ux-ui-designer.md`, `agents/ui-prototyper.md`, `skills/ui-prototyping/SKILL.md`, Etapa 4.3 e `templates/sprint/04_QA_AND_SECURITY_REPORT.md` (`DF-019`) com enquadramento divergente `Name the Default -> Anchor -> Pivot`, sequência ordenada de revisão de UI em 9 passagens (atribuição CC BY 4.0 em `THIRD_PARTY_NOTICES.md`), endurecimento anti-slop estrutural e QA visual opcional por CLI via `vercel-labs/agent-browser`.

## [v0.8.0] - 2026-12-29
### Adicionado
- Adicionada pergunta obrigatória de visibilidade do repositório (`PUBLIC` ou `PRIVATE`) nas Etapas 00 e 01 (`DF-014`), ativando automaticamente o perfil de endurecimento para repositórios públicos.
- Adicionado `scripts/git_privacy_hygiene.py` (com testes unitários) para auditoria de privacidade em arquivos e histórico Git, limpeza de branches remotas já mergeadas e reescrita segura de histórico com backup prévio em `.bundle`.
- Adicionados o 8º subagente `agents/release-manager.md`, `skills/release-management/SKILL.md`, `scripts/release_notes_helper.py` (com testes unitários), changelogs bilíngues espelhados `CHANGELOG.md` e `CHANGELOG.pt-BR.md`, tabela dos últimos 3 releases nos dois READMEs e workflow pós-merge `.github/workflows/release.yml` (`DF-016`).

### Segurança
- Evoluídos `agents/security-auditor.md` e as Etapas 02.4 e 04.1 (`DF-015`) com auditoria em 4 fases: Coverage Ledger de fronteiras de confiança, lacunas explícitas de cobertura, validação adversarial independente, vereditos em 3 estados (`confirmed`, `needs_validation`, `rejected`) e checagem de *prompt injection* em skills de terceiros.
- Removidas referências privadas fixas do `.github/workflows/ci.yml` e ativada checagem genérica anti-leak de caminhos locais, e-mails pessoais e IPs de rede privada com `permissions:` mínimas no CI.

## [v0.7.0] - 2026-12-18
### Adicionado
- Adicionados o subagente `ui-prototyper` e a skill `skills/ui-prototyping/SKILL.md` (`DF-013`) com o Portão de Aprovação de Protótipo na Etapa 2.2b (Checkpoint #1.5) antes do código de produção na Etapa 03.
- Adicionadas regras para protótipos HTML clicáveis offline e zero-build com Barra de Revisão integrada (variantes, viewports por plataforma, estados `Default`/`Loading`/`Empty`/`Error`/`Stress` e seletor de idioma ao vivo).
- Adicionado arquivamento sob demanda apenas do protótipo vencedor em `docs/ai-context/prototypes/`, indexado no `DESIGN.md` para não inflar o consumo de tokens nas sprints seguintes.

## [v0.6.0] - 2026-12-18
### Adicionado
- Adicionado o linter determinístico `scripts/humanizer_lint.py` (EN e PT-BR) com testes unitários aplicados nas Etapas 00, 04, 06, 07, Fast-Track e GitHub Actions CI (`DF-011`).
- Adicionados `skills/archify-diagrams/SKILL.md`, diagramas SVG estáticos sem JavaScript em `docs/assets/` e templates bilíngues reutilizáveis em `templates/README*.md`.
- Adicionados `LICENSE` (MIT), `LEGAL_NOTICE.md` e `LEGAL_NOTICE.pt-BR.md` (Brasil/LGPD/GDPR), `CONTRIBUTING.md`, `SECURITY.md` e `THIRD_PARTY_NOTICES.md`.

### Segurança
- Reforçado o `.github/workflows/ci.yml` com bloqueio de caminhos locais de máquina, validação XML sem scripts em SVGs e verificação de integridade de links Markdown.

## [v0.5.0] - 2026-12-18
### Adicionado
- Adicionados a skill e o subagente `legal-compliance` (`DF-007`), o subagente `ux-ui-designer` com `DESIGN.md` multiplataforma (`DF-008`) e a matriz viva `REGRESSION_MATRIX.md` mapeada 1:1 com o `DELIVERIES.md` (`DF-009`).
- Adicionados o preflight automático de Git e PR em `scripts/github_pr_helper.py` (`DF-010`) e o QA de paridade multilíngue i18n e troca de idioma ao vivo (`DF-012`).
- Incorporados a trava de 3 tentativas na causa raiz, verificação real antes de concluir, correção Red-Green orientada a testes, modo opcional `Grill-Me` e revisão de diff contra contrato na Etapa 4.1.

## [v0.4.0] - 2026-12-16
### Adicionado
- Adicionados `scripts/ollama_model_advisor.py` e `skills/ollama-model-advisor/SKILL.md` (`DF-004`) para calcular RAM/VRAM disponível com folga para SO e Docker em modelos locais no Ollama.
- Exigida consistência de locale na interface e padrão `YYYY-MM-DD HH:MM:SS <TZ>` no fuso local detectado (`DF-005`), além de reconciliação completa pós-HITL na Etapa 06 (`DF-006`).
- Adicionados `create-pr` e `wait-checks` ao `scripts/github_pr_helper.py` para abertura automática de PR e monitoramento de CI verde na Etapa 07.

## [v0.3.1] - 2026-12-16
### Corrigido
- Declarados `subagent: true`, `mainAgent: false` e permissões explícitas `tools:` de escrita e terminal em todos os subagentes do plugin (`DF-003`), com validação automática no CI.

## [v0.3.0] - 2026-12-16
### Adicionado
- Adicionado o padrão de observabilidade e logs estruturados (`correlation_id`, níveis padronizados, redação de segredos e leitura local em 1 comando) nas Etapas 00 a 05 e nos templates (`DF-002`).

## [v0.2.0] - 2026-12-15
### Segurança
- Adicionados `hooks.json` e `scripts/secret_and_merge_guard.py` (`DF-001`) para bloquear merges e aprovações automáticas de PR, pushes diretos na `main`/`master`, `--force`/`-f` e vazamento de segredos no stage.

## [v0.1.0] - 2026-12-15
### Adicionado
- Pré-lançamento inicial do `Dev Factory` (`DF-000`) com `rules/AGENTS.md`, Etapas 00 a 07, `fast-track-hotfix`, `humanizer`, `ponytail-minimalism`, 4 subagentes sincronizados por contrato, templates AI-first e CI no GitHub Actions.
