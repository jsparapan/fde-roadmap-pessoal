# P1 · Triagem de mensagens de clientes

**Nível:** Começo · **Duração estimada:** 1–2 semanas

[← Projetos](../README.md)

**Antes de começar, termine:** [M3 · Avaliação (evals)](../../estudo/M03-avaliacao.md), [M4 · Construir com agentes de código (AI SDLC)](../../estudo/M04-construir-com-agentes-de-codigo.md)

## O problema do cliente

O time de atendimento da Aurora lê manualmente milhares de comentários e mensagens por mês para descobrir o que é reclamação de entrega, produto com defeito, pedido de reembolso ou elogio, e para extrair número do pedido e urgência.

## A lição de FDE

O objetivo escondido: concluir, pelo Portão 1, que isso **não** precisa de um agente. Uma chamada bem feita com saída estruturada, mais código em volta, resolve. Aprender a dizer isso ao cliente é parte do trabalho de FDE.

## Passos do fluxo exercitados

- [01 · Priorizar o caso de uso](../../fluxo/01-priorizar.md)
- [02 · Descobrir o caso de uso](../../fluxo/02-descobrir.md)
- [05 · Desenhar os critérios de aceite](../../fluxo/05-criterios-de-aceite.md)
- [06 · Construir o protótipo](../../fluxo/06-prototipo.md)
- [07 · Criar os evals](../../fluxo/07-evals.md)
- [08 · Hillclimbing nos evals](../../fluxo/08-hillclimbing.md)

## Temas que você vai aplicar

[LLM vs agent](../../temas/06-agentes-e-ferramentas.md#llm-vs-agent) `visto`, [Prompt engineering](../../temas/04-prompt-e-contexto.md#prompt-engineering) `visto`, [System prompt](../../temas/04-prompt-e-contexto.md#system-prompt) `visto`, [In context learning](../../temas/04-prompt-e-contexto.md#in-context-learning), [Constrained decoding](../../temas/06-agentes-e-ferramentas.md#constrained-decoding), [Confusion matrix](../../temas/01-ml-essencial.md#confusion-matrix), [Precision/recall](../../temas/01-ml-essencial.md#precision-recall), [LLM evaluation](../../temas/08-avaliacao-e-observabilidade.md#llm-evaluation) `visto`, [Train/val/test split](../../temas/01-ml-essencial.md#split), [Temperature](../../temas/02-como-llms-funcionam.md#temperature) `visto`

## Dados

Comentários das avaliações (`order_reviews`) do dataset da Olist.

## Entregáveis

- [ ] Mini-ARD de uma página com a decisão do Portão 1
- [ ] Critérios de aceite (precisão por classe, erro crítico: reembolso classificado como elogio)
- [ ] Golden dataset de ~200 mensagens rotuladas por você, com o porquê, + 50 guardadas
- [ ] Harness: `python -m evals.run` → matriz de confusão e precisão/recall por classe
- [ ] Classificador versionado (v1, v2, ...) com histórico de notas

## Roteiro de implementação

1. [ ] Ler 100 comentários reais e escrever a taxonomia de classes (como um SME faria).
2. [ ] Preencher o mini-ARD e o checklist de priorização; registrar por que não é um agente.
3. [ ] Rotular 250 mensagens num CSV com coluna `motivo`; separar 50 como conjunto guardado.
4. [ ] Escrever o harness de avaliação antes do classificador.
5. [ ] v1: system prompt + JSON schema (classe, urgência, numero_pedido, confiança).
6. [ ] Rodar o harness, agrupar erros, corrigir o modo mais comum, repetir (hillclimbing).
7. [ ] Adicionar exemplos difíceis ao prompt (in-context learning) e medir de novo.
8. [ ] Rodar uma única vez no conjunto guardado e registrar o resultado final.
9. [ ] Expor como API (FastAPI) com endpoint `/triagem`.

## Pronto quando

- [ ] Um comando gera a nota
- [ ] Erro crítico abaixo da meta definida por você antes de começar
- [ ] README do projeto explica a decisão de não usar agente

## Stack sugerida

Python, FastAPI, API do Claude com saída estruturada, pandas, pytest. (Sugestão; troque pelo que fizer sentido.)

## Extensões

- Comparar um modelo pequeno vs grande no mesmo harness (prepara o P7).
- Usar logprobs ou campo de confiança para mandar casos duvidosos a um humano.

## Diário do projeto

| Data | Versão | Nota no eval | O que mudei | Próximo passo |
|---|---|---|---|---|
| | v1 | | | |
