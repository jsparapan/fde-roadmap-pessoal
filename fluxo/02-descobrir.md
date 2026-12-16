# Passo 02 · Descobrir o caso de uso

**Fase 2 · Descobrir e desenhar**

[← 01 Priorizar o caso de uso](01-priorizar.md) · [Fluxo](README.md) · [03 Desenhar a arquitetura do agente →](03-arquitetura-do-agente.md)

> Entender como o trabalho é feito de verdade, inclusive o que não está escrito.

## O que acontece

- Sessões profundas com SMEs e engenheiros, observando o fluxo de ponta a ponta: cada passo e cada ferramenta.
- Registrar a linha de base: volume, tempo de ciclo, taxa de erro e uma medida de qualidade.
- Escrever o Agent Requirement Document (ARD) desde o primeiro dia; as lacunas dele viram a pauta de cada sessão.

## Entregáveis

- [ ] ARD (problema e impacto, fluxo atual, escopo, guardrails e revisão humana, avaliação, segurança e governança, papéis/riscos/cronograma)
- [ ] Linha de base de métricas

Template: [`templates/ARD.md`](../templates/ARD.md)

## O que você precisa saber

**Essencial** (sem isso você trava neste passo):

- [Confusion matrix](../temas/01-ml-essencial.md#confusion-matrix): Tabela de acertos e erros por tipo. É a forma mais clara de mostrar ao cliente onde o agente erra.
- [Precision/recall](../temas/01-ml-essencial.md#precision-recall): Falso alarme vs erro que passou. Em setor regulado, deixar passar costuma custar mais: isso define o peso dos seus corretores.
- [LLM evaluation](../temas/08-avaliacao-e-observabilidade.md#llm-evaluation) `visto`: Métricas, benchmarks e métodos. A base para montar o golden dataset e o harness.
- [Hallucination](../temas/02-como-llms-funcionam.md#hallucination) `visto`: Por que o modelo inventa com confiança. Você vai explicar isso em toda primeira reunião.
- [Context window](../temas/02-como-llms-funcionam.md#context-window) `visto`: Quanto texto o modelo vê de uma vez. Define se cabe o documento inteiro ou se precisa de RAG.
- [Entender bases de código e legado](../temas/15-ai-sdlc.md#sdlc-conhecimento-codigo): Grafos de código, busca semântica entre repositórios, mapas interativos e arqueologia de sistemas antigos para dar base ao agente. Para o FDE: No Passo 02 você precisa entender sistemas do cliente rápido, muitas vezes legados sem documentação.

**Para aprofundar** (quando o caso pedir):

- [Text-to-SQL](../temas/05-rag.md#text-to-sql)
- [OCR](../temas/05-rag.md#ocr) `visto`
- [Multimodal](../temas/03-escolha-de-modelo.md#multimodal) `visto`
- [Int customer](../temas/14-entrevistas.md#int-customer)
- [Contexto para agentes de código](../temas/15-ai-sdlc.md#sdlc-contexto)

## Autoavaliação: eu consigo...

- [ ] Conduzir uma sessão de descoberta e sair com o fluxo atual desenhado passo a passo.
- [ ] Transformar "queremos um agente para X" numa definição de pronto mensurável.
- [ ] Medir a linha de base com os dados que o cliente já tem (aqui sua experiência de analytics brilha).

## Perguntas para fazer ao cliente

- Me mostra um caso real, do início ao fim, na sua tela?
- Qual foi o último caso estranho que você resolveu? Como decidiu?
- Onde essa informação mora: sistema, planilha, cabeça de alguém?
- Como você sabe que um caso foi bem feito?

## Decisões que aparecem aqui

- [Como o modelo vai saber o que o cliente sabe?](../caminhos/decisoes.md#d-conhecimento)

## Onde praticar

- [Triagem de mensagens de clientes](../projetos/01-triagem-de-mensagens/README.md)
- [Analista de dados conversacional (text-to-SQL + MCP)](../projetos/02-analista-de-dados-conversacional/README.md)
- [Agente de análise de reembolso (fluxo completo)](../projetos/04-agente-de-reembolso/README.md)

## Minhas notas

_Escreva aqui o que aprendeu ao aplicar este passo num projeto._
