[English](./README.md) | [Português](./README.pt-BR.md)

# Dev Factory

Um plugin reutilizável para o Antigravity feito para construir e evoluir softwares com um fluxo AI-first em 8 etapas. Ele mantém a disciplina de engenharia, reduz o gasto de tokens e deixa as decisões de produto e merge sob o seu controle.

## O que vem no plugin

- **Regras globais (`rules/AGENTS.md`):** código e documentação técnica 100% em inglês, ferramentas gratuitas/open-source, preflight automático de Git/PR, merge de PR exclusivo do humano, trava contra *scope creep*, verificação com evidência real antes de concluir, trava de 3 tentativas na causa raiz, correções Red-Green para bugs e escrita em duas trilhas (docs internos enxutos para IA vs. textos humanizados para usuários).
- **Skills sob demanda (`skills/`):** Etapas `00` a `07`, `fast-track-hotfix`, `legal-compliance` (revisão automática por gatilhos ou manual de licenças SPDX, IP, LGPD/GDPR e Termos de Uso), `ollama-model-advisor` (analisa hardware e folga de memória para SO e Docker para recomendar modelos locais no Ollama), `humanizer` para textos voltados a humanos e `ponytail-minimalism` para evitar código inchado.
- **Subagentes especializados (`agents/`):** Backend, Frontend, UX/UI Designer (`DESIGN.md` multiplataforma com referências 100% gratuitas/open-source), QA/Integração (dono da `REGRESSION_MATRIX.md` cumulativa e paridade i18n), Auditor de Segurança e Especialista de Legal & Compliance sob demanda.
- **Travas automáticas (`hooks.json` e `scripts/`):**
  - `secret_and_merge_guard.py`: checagem local (`PreToolUse`) que bloqueia `gh pr merge`, `gh pr review --approve`, `git push` direto na `main`/`master`, `git push --force`/`-f`, arquivos `.env`/chaves privadas no stage e segredos de alta confiança.
  - `github_pr_helper.py`: utilitário Python stdlib zero-dependência para preflight automático de Git/PR (`preflight`), abertura automática de PR (`create-pr`) e acompanhamento do CI (`wait-checks`).
- **Templates (`templates/`):** arquivos prontos de memória em `docs/ai-context/` (`PRODUCT.md`, `ARCHITECTURE.md`, `DESIGN.md` multiplataforma, `SECURITY.md`, `DELIVERIES.md`, `REGRESSION_MATRIX.md`, `BACKLOG.md`, `AI_PROPOSALS.md`, `LESSONS_LEARNED.md`) e artefatos de passagem, QA/compliance e HITL por sprint.

## Resumo do Fluxo

1. **Etapa 00 — Bootstrap:** Checagem opcional de ambiguidades (*Grill-Me*), criação de `docs/ai-context/` (incluindo `DESIGN.md` para projetos com UI, `REGRESSION_MATRIX.md`, padrões de logs estruturados, idioma/i18n e baseline legal), GitHub Actions gratuitos, `.gitignore` e backlog inicial.
2. **Etapa 01 — Intake & Backlog (Checkpoint #1):** Executa preflight automático de Git/PR (sem nunca perguntar se o PR anterior foi mergeado), triagem com comitê de 5 áreas (Produto, Engenharia, Segurança, UX/UI, Legal & Compliance), checagem de conflitos e aprovação do PO.
3. **Etapa 02 — Readiness, Contratos, Design & Compliance:** Audita camadas, skills, CI e impacto de regressão (`REGRESSION_MATRIX.md`); roda o `ollama-model-advisor` para LLMs locais; cria ou atualiza o `DESIGN.md` multiplataforma (`ux-ui-designer`); aciona gatilhos legais quando aplicável e escreve o `02_CONTRACT_AND_SECURITY.md`.
4. **Etapa 03 — Engenharia Multiagente:** Executa preflight automático para atualizar a `main` e criar uma branch isolada a partir de `origin/main`; roda apenas as subetapas necessárias seguindo `DESIGN.md`, logs estruturados, paridade i18n e a suíte cumulativa completa (`REGRESSION_MATRIX.md`) com evidência PASS por feature.
5. **Etapa 04 — Quality Gates:** Executa Segurança + Legal + Diff Review contra contrato (`4.1`), Humanizer + Locale/Fuso Horário + Paridade Multi-Idioma i18n (`4.2`) e Conformidade Visual UX/UI contra o `DESIGN.md` (`4.3`).
6. **Etapa 05 — HITL Guiado & Retrospectiva (Checkpoint #2):** Entrega comando único de start, comando único de logs, Smoke Check de fluxos existentes (quando núcleos compartilhados mudarem), checagem de troca de idioma ao vivo (em UIs multi-idioma) e roteiro simples de teste; corrige falhas via Red-Green com trava de 3 tentativas e registra lições aprendidas.
7. **Etapa 06 — Engenharia de Contexto:** Após a aprovação do HITL, revisa todo o histórico de correções e o diff final da branch, reconciliando todos os arquivos em `docs/ai-context/` (garantindo paridade 1:1 entre `DELIVERIES.md` e `REGRESSION_MATRIX.md`) e os READMEs bilíngues.
8. **Etapa 07 — Git, PR & CI (Checkpoint #3):** Organiza commits limpos, sincroniza com a `main`, abre o PR automaticamente (`gh` ou `scripts/github_pr_helper.py`), valida que todos os checks do GitHub Actions ficaram 100% verdes e só então avisa você para o merge manual.

## Como evoluir o Dev Factory (Produto Vivo)

O próprio `dev-factory` segue o mesmo fluxo de produto vivo para evoluir com segurança sem quebrar seus outros projetos:

1. **Capturar lições globais:** Quando algum erro ou melhoria descoberta na Etapa 05 (HITL) valer para todos os softwares futuros, o agente registra a sugestão em `docs/ai-context/AI_PROPOSALS.md` dentro deste plugin.
2. **Revisar e priorizar:** Quando quiser evoluir o método, revise `docs/ai-context/AI_PROPOSALS.md` e `docs/ai-context/BACKLOG.md` aqui no plugin e aprove o que entra na próxima entrega.
3. **Publicar via PR seguro:** Toda alteração no `dev-factory` ocorre em branch apartada (`feat/...`, `fix/...`, `chore/...`), atualiza a `version` no `plugin.json`, passa pelo `Dev Factory CI` (validação de manifesto/skills/agentes, testes unitários e Gitleaks) e aguarda o seu merge manual no GitHub.
4. **Atualizar outros computadores:** Após aprovar o merge, rode `git -C ~/.gemini/config/plugins/dev-factory pull` nas outras máquinas.

## Instalação Local e Sincronização entre Computadores

Clone o repositório em qualquer pasta da sua máquina (por exemplo `~/dev-factory`) e crie o symlink na pasta global de plugins do Antigravity (`~/.gemini/config/plugins/dev-factory`):

```bash
git clone https://github.com/<seu-usuario>/dev-factory.git ~/dev-factory
ln -s ~/dev-factory ~/.gemini/config/plugins/dev-factory
```
