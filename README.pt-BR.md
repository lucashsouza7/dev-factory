[English](./README.md) | [Português](./README.pt-BR.md)

# Dev Factory

Um plugin reutilizável para o Antigravity feito para construir e evoluir softwares com um fluxo AI-first em 8 etapas. Ele mantém a disciplina de engenharia, reduz o gasto de tokens e deixa as decisões de produto e merge sob o seu controle.

## O que vem no plugin

- **Regras globais (`rules/AGENTS.md`):** código e documentação técnica 100% em inglês, ferramentas gratuitas/open-source, merge de PR exclusivo do humano, trava contra *scope creep* e escrita em duas trilhas (docs internos enxutos para IA vs. textos humanizados para usuários).
- **Skills sob demanda (`skills/`):** Etapas `00` a `07`, `fast-track-hotfix`, `ollama-model-advisor` (analisa hardware e folga de memória para SO e Docker para recomendar modelos locais no Ollama), `humanizer` para textos voltados a humanos e `ponytail-minimalism` para evitar código inchado.
- **Subagentes especializados (`agents/`):** Backend, Frontend, QA/Integração e Auditor de Segurança sincronizados por contratos de sprint.
- **Travas automáticas (`hooks.json`):** Checagem local (`PreToolUse`) que bloqueia comandos de `gh pr merge` / `gh pr review --approve` e impede `git commit` / `git push` se houver arquivos `.env`, chaves privadas ou tokens de API no stage.
- **Templates (`templates/`):** Arquivos prontos de memória em `docs/ai-context/` (incluindo `BACKLOG.md`, `AI_PROPOSALS.md`, o padrão de Observabilidade e Logs estruturados e o padrão de Idioma, Locale, Data/Hora e Fuso Horário em `ARCHITECTURE.md`) e artefatos de passagem e HITL por sprint.

## Resumo do Fluxo

1. **Etapa 00 — Bootstrap:** Cria `docs/ai-context/` (já com os padrões de logs estruturados e de idioma/locale/fuso horário), configura GitHub Actions gratuitos, `.gitignore` e o backlog inicial.
2. **Etapa 01 — Intake & Backlog (Checkpoint #1):** Revisa novas demandas junto com `AI_PROPOSALS.md`, verifica conflitos com o que já existe e pede sua aprovação na prioridade e no escopo da sprint.
3. **Etapa 02 — Readiness, Contratos & Segurança:** Audita skills, ferramentas e CI necessários; roda o `ollama-model-advisor` quando o projeto usa LLMs locais; escreve o `CONTRACT.md` (com contratos de observabilidade e locale/fuso horário) e o checklist de segurança da sprint.
4. **Etapa 03 — Engenharia Multiagente:** Abre uma branch apartada e executa apenas as subetapas necessárias (Infra/Dados, Backend, Frontend, Integração, QA Automatizado) seguindo o `CONTRACT.md`, validando logs estruturados, `correlation_id` e testes de consistência de idioma e fuso horário.
5. **Etapa 04 — Quality Gates:** Executa o Security Gate (incluindo checagem de redação de segredos e PII nos logs), passa todos os textos exibidos a humanos pelo `humanizer` e confirma ausência de mistura de idiomas em telas/datas e formato `YYYY-MM-DD HH:MM:SS <TZ>` no fuso local detectado.
6. **Etapa 05 — HITL Guiado & Retrospectiva (Checkpoint #2):** Entrega um comando único para subir a aplicação, um comando para ver os logs em caso de erro e um roteiro simples de teste; corrige falhas e registra lições aprendidas em `LESSONS_LEARNED.md`.
7. **Etapa 06 — Engenharia de Contexto:** Após a aprovação do HITL, revisa todo o histórico de correções da conversa e o diff final da branch, atualizando todos os arquivos afetados em `docs/ai-context/` e os READMEs bilíngues antes da Etapa 07.
8. **Etapa 07 — Git, PR & CI (Checkpoint #3):** Organiza os commits, resolve conflitos com a `main`, abre o PR automaticamente (`gh` ou `scripts/github_pr_helper.py`), valida que todos os checks do GitHub Actions ficaram 100% verdes e só então avisa você para o merge manual.

## Como evoluir o Dev Factory (Produto Vivo)

O próprio `dev-factory` segue o mesmo fluxo de produto vivo para evoluir com segurança sem quebrar seus outros projetos:

1. **Capturar lições globais:** Quando algum erro ou melhoria descoberta na Etapa 05 (HITL) de qualquer projeto valer para todos os softwares futuros, o agente registra a sugestão em `docs/ai-context/AI_PROPOSALS.md` dentro deste plugin.
2. **Revisar e priorizar:** Quando quiser evoluir o método, revise `docs/ai-context/AI_PROPOSALS.md` e `docs/ai-context/BACKLOG.md` aqui no plugin e aprove o que entra na próxima melhoria.
3. **Publicar via PR seguro:** Toda alteração no `dev-factory` é feita em branch apartada (`feat/...`, `fix/...`, `chore/...`), atualiza a `version` no `plugin.json`, passa pelo `Dev Factory CI` (validação do manifesto, testes unitários dos hooks e Gitleaks) e aguarda o seu merge manual no GitHub.
4. **Atualizar outros computadores:** Após aprovar o merge, rode `git -C /Users/lucashsouza7/Documents/DevFactory pull` (ou `git -C ~/.gemini/config/plugins/dev-factory pull` via symlink) nas outras máquinas.

## Workspace Local e Sincronização entre Computadores

O repositório Git principal fica em `/Users/lucashsouza7/Documents/DevFactory`, ligado por symlink à pasta global de plugins do Antigravity (`~/.gemini/config/plugins/dev-factory`). Em um computador novo, clone e crie o symlink com:

```bash
git clone https://github.com/<seu-usuario>/dev-factory.git /Users/lucashsouza7/Documents/DevFactory
ln -s /Users/lucashsouza7/Documents/DevFactory ~/.gemini/config/plugins/dev-factory
```
