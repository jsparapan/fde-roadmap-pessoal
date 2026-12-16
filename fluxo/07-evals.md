# Passo 07 · Criar os evals

**Fase 3 · Construir, avaliar e provar em produção**

[← 06 Construir o protótipo](06-prototipo.md) · [Fluxo](README.md) · [08 Hillclimbing nos evals →](08-hillclimbing.md)

> Medir o agente contra casos reais, com um comando só.

## O que acontece

- Golden dataset de casos reais: as entradas que o agente vê e as saídas que o trabalho deveria produzir.
- Melhor fonte: snapshots de todos os sistemas lidos, cobrindo todos os casos de um período, servidos por MCPs simulados idênticos aos de produção. Alternativas: histórico anotado por SMEs ou histórico mascarado. Sintético só no protótipo.
- Regras: congelar entradas como o agente as vê, respeitar proporções de produção, guardar o porquê de cada rótulo, versionar e travar, manter um conjunto separado e combinar o tratamento de dados sensíveis.
- Corretores: código quando dá para comparar exatamente; modelo com rubrica dos SMEs para julgamento. O peso segue o custo do erro.
- Ferramental: tela simples de revisão para SMEs e harness que roda, corrige e pontua tudo.

## Entregáveis

- [ ] Golden dataset versionado + conjunto separado
- [ ] Harness de avaliação (um comando → nota)
- [ ] Rubricas dos corretores

## O que você precisa saber

**Essencial** (sem isso você trava neste passo):

- [LLM evaluation](../temas/08-avaliacao-e-observabilidade.md#llm-evaluation) `visto`: Métricas, benchmarks e métodos. A base para montar o golden dataset e o harness.
- [LLM as judge](../temas/08-avaliacao-e-observabilidade.md#llm-as-judge) `visto`: Um modelo corrige outro usando uma rubrica. Para casos de julgamento onde não há resposta exata.
- [Agent evaluation](../temas/08-avaliacao-e-observabilidade.md#agent-evaluation): Avaliar resultado final e trajetória (ferramentas certas, ordem certa).
- [Train/val/test split](../temas/01-ml-essencial.md#split): Separar dados para não se enganar. É a mesma ideia do conjunto de avaliação "guardado" que nunca entra no hillclimbing.
- [Precision/recall](../temas/01-ml-essencial.md#precision-recall): Falso alarme vs erro que passou. Em setor regulado, deixar passar costuma custar mais: isso define o peso dos seus corretores.
- [RAG evaluation](../temas/08-avaliacao-e-observabilidade.md#rag-evaluation) `visto`: Avaliar busca e resposta separadamente. Você viu RAGAS na trilha.
- [Verificação do que o agente produz](../temas/15-ai-sdlc.md#sdlc-verificacao): Testes baseados em propriedades, testes diferenciais e verificação formal como formas de checar código gerado sem ler cada linha. Para o FDE: É o mesmo raciocínio dos evals do Passo 07, aplicado ao código que você escreve com agentes.

**Para aprofundar** (quando o caso pedir):

- [Synthetic data](../temas/11-fine-tuning.md#synthetic-data) `visto`
- [Logprobs](../temas/02-como-llms-funcionam.md#logprobs)
- [Bias variance](../temas/01-ml-essencial.md#bias-variance)
- [Confusion matrix](../temas/01-ml-essencial.md#confusion-matrix)

## Autoavaliação: eu consigo...

- [ ] Montar um golden dataset a partir de snapshots de produção.
- [ ] Escrever um corretor por código e um por modelo com rubrica.
- [ ] Rodar tudo com um comando e comparar duas versões sem me enganar.

## Perguntas para fazer ao cliente

- Você pode rotular estes 30 casos e escrever o porquê de cada decisão?

## Onde praticar

- [Triagem de mensagens de clientes](../projetos/01-triagem-de-mensagens/README.md)
- [Analista de dados conversacional (text-to-SQL + MCP)](../projetos/02-analista-de-dados-conversacional/README.md)
- [Assistente de políticas com RAG](../projetos/03-assistente-de-politicas-rag/README.md)
- [Agente de análise de reembolso (fluxo completo)](../projetos/04-agente-de-reembolso/README.md)

## Minhas notas

_Escreva aqui o que aprendeu ao aplicar este passo num projeto._
