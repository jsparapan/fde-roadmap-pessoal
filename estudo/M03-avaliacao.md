# M3 · Avaliação (evals)

**Duração:** 2 semanas

[← M2](M02-prompt-e-contexto.md) · [Plano](README.md) · [M4 →](M04-construir-com-agentes-de-codigo.md)

> Saber medir se um sistema com LLM funciona. É a maior lacuna de quem só estudou e o que mais diferencia um FDE.

## Temas essenciais

- [ ] [Confusion matrix](../temas/01-ml-essencial.md#confusion-matrix): Tabela de acertos e erros por tipo. É a forma mais clara de mostrar ao cliente onde o agente erra. · [ler](https://outcomeschool.com/blog/confusion-matrix)
- [ ] [Precision/recall](../temas/01-ml-essencial.md#precision-recall): Falso alarme vs erro que passou. Em setor regulado, deixar passar costuma custar mais: isso define o peso dos seus corretores. · [ler](https://outcomeschool.com/blog/precision-vs-recall)
- [ ] [Train/val/test split](../temas/01-ml-essencial.md#split): Separar dados para não se enganar. É a mesma ideia do conjunto de avaliação "guardado" que nunca entra no hillclimbing. · [ler](https://outcomeschool.com/blog/train-validation-test-split)
- [ ] [LLM evaluation](../temas/08-avaliacao-e-observabilidade.md#llm-evaluation) `visto`: Métricas, benchmarks e métodos. A base para montar o golden dataset e o harness. · [ler](https://outcomeschool.com/blog/llm-evaluation)
- [ ] [LLM as judge](../temas/08-avaliacao-e-observabilidade.md#llm-as-judge) `visto`: Um modelo corrige outro usando uma rubrica. Para casos de julgamento onde não há resposta exata. · [ler](https://outcomeschool.com/blog/llm-as-a-judge)

## Complementares (quando sobrar tempo ou o assunto pedir)

- [ ] [Bias variance](../temas/01-ml-essencial.md#bias-variance): Modelo simples demais erra sempre; complexo demais decora. Ajuda a reconhecer quando um prompt está "decorando" o conjunto de eval. · [ler](https://outcomeschool.com/blog/bias-variance-tradeoff)
- [ ] [Synthetic data](../temas/11-fine-tuning.md#synthetic-data) `visto`: Dados gerados por modelos para treinar. No fluxo da Anthropic, evitado em evals além do protótipo. · [ler](https://outcomeschool.com/blog/synthetic-data-for-llms)

## Exercício

Rotule 30 comentários reais da Olist em 4 classes, com o motivo de cada rótulo. Rode um classificador por prompt, calcule a matriz de confusão e precisão/recall com pandas. Depois escreva uma rubrica, use um LLM como juiz em 10 casos e compare com as suas notas.

## Autoavaliação: eu consigo...

- [ ] Montar um pequeno golden dataset e separar um conjunto guardado.
- [ ] Calcular e interpretar precisão e recall para o cliente.
- [ ] Escrever uma rubrica para LLM-as-judge e saber quando não confiar nela.
- [ ] Explicar por que deixar passar um erro pode custar mais que um falso alarme.

## Onde isso aparece no trabalho de FDE

Passos do fluxo (estudado no M10) que usam estes temas: [05 · Desenhar os critérios de aceite](../fluxo/05-criterios-de-aceite.md), [07 · Criar os evals](../fluxo/07-evals.md), [08 · Hillclimbing nos evals](../fluxo/08-hillclimbing.md)

## Minhas notas

_O que aprendi, dúvidas, o que quero aprofundar._
