---
name: novo-projeto
description: Cria a estrutura de trabalho de um projeto do roadmap (P1 a P7) dentro de projetos/<nn-nome>/, copiando os templates do fluxo e preparando pastas de código, evals e dados. Use quando eu disser "começar o P1", "criar o projeto X" ou "abrir a pasta do projeto".
---

# Criar a estrutura de um projeto

1. Leia `projetos/<nn-nome>/README.md` para saber quais passos do fluxo o projeto exercita.
2. Dentro da pasta do projeto, crie:
   - `docs/` com cópias dos templates de `templates/` que correspondem aos passos do projeto
     (Passo 01 → `checklist-priorizacao.md`; Passo 02 → `ARD.md` e `sessao-descoberta.md`;
     Passo 05 → `criterios-de-aceite.md`; Passo 11 → `go-no-go.md`; Passos 09/12/13 → `runbook.md`).
     No topo de cada cópia, troque o nome do agente/caso pelo nome do projeto.
   - `evals/` com um `README.md` explicando: onde fica o golden dataset, o conjunto guardado
     (que nunca entra no hillclimbing) e o comando que roda a avaliação.
   - `src/` vazio (com `.gitkeep`).
   - `data/` com um `README.md` dizendo de onde vêm os dados; dados brutos vão em `data/raw/` (fora do Git).
3. Não escreva código do agente nem prompts ainda: o primeiro passo é sempre preencher o template.
4. No "Diário do projeto" do README, adicione uma linha com a data de hoje e "estrutura criada".
5. Mostre a árvore de arquivos criada e diga qual template devo preencher primeiro.
