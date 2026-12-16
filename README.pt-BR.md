[English](./README.md) | [Português](./README.pt-BR.md)

# Dev Factory

Um plugin reutilizável para o Antigravity feito para construir e evoluir softwares com um fluxo AI-first em 8 etapas. Ele mantém a disciplina de engenharia, reduz o gasto de tokens e deixa as decisões de produto e merge sob o seu controle.

## O que vem no plugin

- **Regras globais (`rules/AGENTS.md`):** código e documentação técnica 100% em inglês, ferramentas gratuitas/open-source, merge de PR exclusivo do humano, trava contra *scope creep* e escrita em duas trilhas (docs internos enxutos para IA vs. textos humanizados para usuários).
- **Skills sob demanda (`skills/`):** Etapas `00` a `07`, fluxo rápido `fast-track-hotfix`, `humanizer` para textos voltados a humanos e `ponytail-minimalism` para evitar código inchado.
- **Subagentes especializados (`agents/`):** Backend, Frontend, QA/Integração e Auditor de Segurança sincronizados por contratos de sprint.
- **Templates (`templates/`):** Arquivos prontos de memória em `docs/ai-context/` (incluindo `BACKLOG.md` e `AI_PROPOSALS.md`) e artefatos de passagem por sprint.

## Resumo do Fluxo

1. **Etapa 00 — Bootstrap:** Cria `docs/ai-context/`, configura GitHub Actions gratuitos, `.gitignore` e o backlog inicial.
2. **Etapa 01 — Intake & Backlog (Checkpoint #1):** Revisa novas demandas junto com `AI_PROPOSALS.md`, verifica conflitos com o que já existe e pede sua aprovação na prioridade e no escopo da sprint.
3. **Etapa 02 — Readiness, Contratos & Segurança:** Audita skills, ferramentas e CI necessários; escreve o `CONTRACT.md` e o checklist de segurança da sprint.
4. **Etapa 03 — Engenharia Multiagente:** Abre uma branch apartada e executa apenas as subetapas necessárias (Infra/Dados, Backend, Frontend, Integração, QA Automatizado) seguindo o `CONTRACT.md`.
5. **Etapa 04 — Quality Gates:** Executa o Security Gate e passa todos os textos exibidos a humanos pelo `humanizer`.
6. **Etapa 05 — HITL Guiado & Retrospectiva (Checkpoint #2):** Entrega um comando único para subir a aplicação e um roteiro simples de teste; corrige falhas e registra lições aprendidas em `LESSONS_LEARNED.md`.
7. **Etapa 06 — Engenharia de Contexto:** Atualiza a memória AI-first, o histórico de entregas e os READMEs bilíngues.
8. **Etapa 07 — Git, PR & CI (Checkpoint #3):** Organiza os commits, resolve conflitos com a `main`, abre o PR, acompanha o GitHub Actions até ficar verde e aguarda o seu merge manual.

## Sincronizando entre computadores

Esta pasta do plugin é um repositório Git. Suba para o seu GitHub e restaure tudo em um computador novo com um único comando:

```bash
git clone https://github.com/<seu-usuario>/dev-factory.git ~/.gemini/config/plugins/dev-factory
```
