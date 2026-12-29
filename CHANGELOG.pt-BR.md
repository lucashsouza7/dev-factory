[English](./CHANGELOG.md) | [Português](./CHANGELOG.pt-BR.md)

# Histórico de Versões

Todas as mudanças relevantes do `Dev Factory` são documentadas neste arquivo. O formato segue o padrão [Keep a Changelog](https://keepachangelog.com/pt-BR/1.1.0/) e o versionamento segue o [Semantic Versioning](https://semver.org/lang/pt-BR/spec/v2.0.0.html).

## [v2.2.0] - 2026-12-29
### Adicionado
- Adicionada pergunta obrigatória de visibilidade do repositório (`PUBLIC` ou `PRIVATE`) nas Etapas 00 e 01 (`DF-014`), ativando automaticamente o perfil de endurecimento para repositórios públicos.
- Adicionado `scripts/git_privacy_hygiene.py` (com testes unitários) para auditoria de privacidade em arquivos e histórico Git, limpeza de branches remotas já mergeadas e reescrita segura de histórico com backup prévio em `.bundle`.
- Adicionados o 8º subagente `agents/release-manager.md`, `skills/release-management/SKILL.md`, `scripts/release_notes_helper.py` (com testes unitários), changelogs bilíngues espelhados `CHANGELOG.md` e `CHANGELOG.pt-BR.md`, tabela dos últimos 3 releases nos dois READMEs e workflow pós-merge `.github/workflows/release.yml` (`DF-016`).

### Segurança
- Evoluídos `agents/security-auditor.md` e as Etapas 02.4 e 04.1 (`DF-015`) com auditoria em 4 fases: Coverage Ledger de example-projects de confiança, lacunas explícitas de cobertura, validação adversarial independente, vereditos em 3 estados (`confirmed`, `needs_validation`, `rejected`) e checagem de *prompt injection* em skills de terceiros.
- Removidas referências privadas fixas do `.github/workflows/ci.yml` e ativada checagem genérica anti-leak de caminhos locais, e-mails pessoais e IPs de rede privada com `permissions:` mínimas no CI.

## [v2.1.0] - 2026-12-18
### Adicionado
- Adicionados o subagente `ui-prototyper` e a skill `skills/ui-prototyping/SKILL.md` (`DF-013`) com o Portão de Aprovação de Protótipo na Etapa 2.2b (Checkpoint #1.5) antes do código de produção na Etapa 03.
- Adicionadas regras para protótipos HTML clicáveis offline e zero-build com Barra de Revisão integrada (variantes, viewports por plataforma, estados `Default`/`Loading`/`Empty`/`Error`/`Stress` e seletor de idioma ao vivo).
- Adicionado arquivamento sob demanda apenas do protótipo vencedor em `docs/ai-context/prototypes/`, indexado no `DESIGN.md` para não inflar o consumo de tokens nas sprints seguintes.

## [v2.0.0] - 2026-12-18
### Adicionado
- Adicionado o linter determinístico `scripts/humanizer_lint.py` (EN e PT-BR) com testes unitários aplicados nas Etapas 00, 04, 06, 07, Fast-Track e GitHub Actions CI (`DF-011`).
- Adicionados `skills/archify-diagrams/SKILL.md`, diagramas SVG estáticos sem JavaScript em `docs/assets/` e templates bilíngues reutilizáveis em `templates/README*.md`.
- Adicionados `LICENSE` (MIT), `LEGAL_NOTICE.md` e `LEGAL_NOTICE.pt-BR.md` (Brasil/LGPD/GDPR), `CONTRIBUTING.md`, `SECURITY.md` e `THIRD_PARTY_NOTICES.md`.

### Segurança
- Reforçado o `.github/workflows/ci.yml` com bloqueio de caminhos locais de máquina, validação XML sem scripts em SVGs e verificação de integridade de links Markdown.

## [v1.4.0] - 2026-12-18
### Adicionado
- Adicionados a skill e o subagente `legal-compliance` (`DF-007`), o subagente `ux-ui-designer` com `DESIGN.md` multiplataforma (`DF-008`) e a matriz viva `REGRESSION_MATRIX.md` mapeada 1:1 com o `DELIVERIES.md` (`DF-009`).
- Adicionados o preflight automático de Git e PR em `scripts/github_pr_helper.py` (`DF-010`) e o QA de paridade multilíngue i18n e troca de idioma ao vivo (`DF-012`).
- Incorporados a trava de 3 tentativas na causa raiz, verificação real antes de concluir, correção Red-Green orientada a testes, modo opcional `Grill-Me` e revisão de diff contra contrato na Etapa 4.1.

## [v1.3.0] - 2026-12-16
### Adicionado
- Adicionados `scripts/ollama_model_advisor.py` e `skills/ollama-model-advisor/SKILL.md` (`DF-004`) para calcular RAM/VRAM disponível com folga para SO e Docker em modelos locais no Ollama.
- Exigida consistência de locale na interface e padrão `YYYY-MM-DD HH:MM:SS <TZ>` no fuso local detectado (`DF-005`), além de reconciliação completa pós-HITL na Etapa 06 (`DF-006`).
- Adicionados `create-pr` e `wait-checks` ao `scripts/github_pr_helper.py` para abertura automática de PR e monitoramento de CI verde na Etapa 07.

## [v1.2.1] - 2026-12-16
### Corrigido
- Declarados `subagent: true`, `mainAgent: false` e permissões explícitas `tools:` de escrita e terminal em todos os subagentes do plugin (`DF-003`), com validação automática no CI.

## [v1.2.0] - 2026-12-16
### Adicionado
- Adicionado o padrão de observabilidade e logs estruturados (`correlation_id`, níveis padronizados, redação de segredos e leitura local em 1 comando) nas Etapas 00 a 05 e nos templates (`DF-002`).

## [v1.1.0] - 2026-12-15
### Segurança
- Adicionados `hooks.json` e `scripts/secret_and_merge_guard.py` (`DF-001`) para bloquear merges e aprovações automáticas de PR, pushes diretos na `main`/`master`, `--force`/`-f` e vazamento de segredos no stage.

## [v1.0.0] - 2026-12-15
### Adicionado
- Lançamento inicial do `Dev Factory` (`DF-000`) com `rules/AGENTS.md`, Etapas 00 a 07, `fast-track-hotfix`, `humanizer`, `ponytail-minimalism`, 4 subagentes sincronizados por contrato, templates AI-first e CI no GitHub Actions.
