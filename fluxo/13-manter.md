# Passo 13 · Manter o agente

**Fase 5 · Sustentar**

[← 12 Planejar o rollout](12-rollout.md) · [Fluxo](README.md)

> Operar o agente sem depender do time que o construiu, até ele ser aposentado.

## O que acontece

- Dono nomeado antes do go-live (tech lead do caso + líder dos SMEs), cuidando de runbooks, evals, prompts e rollback.
- Processo padrão de release: mudanças de prompt, ferramenta e modelo revisadas, testadas no eval e liberadas em etapas.
- Medir: QA por amostragem, regressão a cada mudança (inclusive troca de modelo), alertas de drift e de custo por caso. Erros achados viram casos do golden dataset.
- Manter agente e SOP alinhados nos dois sentidos.

## Entregáveis

- [ ] Runbook
- [ ] Eval de regressão no pipeline de release
- [ ] Painel de qualidade, drift e custo por caso

Template: [`templates/runbook.md`](../templates/runbook.md)

## O que você precisa saber

**Essencial** (sem isso você trava neste passo):

- [LLMOps](../temas/12-system-design-e-infra.md#llmops): Operar sistemas com LLM: versões de prompt, evals de regressão, custo. É o dia a dia do Passo 13.
- [Drift](../temas/08-avaliacao-e-observabilidade.md#drift): Os dados mudam ou a regra muda. Explica por que o agente piora sozinho e por que monitorar sempre.
- [Observability](../temas/08-avaliacao-e-observabilidade.md#observability) `visto`: Traces, spans e métricas. Sem isso não dá para ler o que o agente fez nem fazer hillclimbing.
- [LLM evaluation](../temas/08-avaliacao-e-observabilidade.md#llm-evaluation) `visto`: Métricas, benchmarks e métodos. A base para montar o golden dataset e o harness.
- [Medir o impacto real da IA](../temas/15-ai-sdlc.md#sdlc-medicao): DORA, métricas de produtividade como insumo ligado a valor de negócio, lei de Goodhart e a constatação de que mais agentes não aceleram a entrega por si só. Para o FDE: Ligado à linha de base do Passo 02 e às métricas do Passo 13: o cliente vai perguntar "quanto melhorou?".

**Para aprofundar** (quando o caso pedir):

- [Continual learning](../temas/11-fine-tuning.md#continual-learning)
- [Distillation](../temas/11-fine-tuning.md#distillation)
- [Quantization](../temas/10-latencia-e-custo.md#quantization) `visto`
- [vLLM](../temas/10-latencia-e-custo.md#vllm) `visto`
- [Software factories](../temas/15-ai-sdlc.md#sdlc-fabrica)
- [Custo e tokens de agentes de código](../temas/15-ai-sdlc.md#sdlc-custo)

## Autoavaliação: eu consigo...

- [ ] Rodar uma troca de modelo como rotina, com evidência de que nada piorou.
- [ ] Montar um painel de custo por caso e drift a partir dos traces.

## Perguntas para fazer ao cliente

- O SOP mudou este mês? O que precisa mudar no agente?

## Decisões que aparecem aqui

- [Está lento ou caro demais. O que fazer?](../caminhos/decisoes.md#d-latencia)

## Onde praticar

- [Produção e operação da plataforma Aurora](../projetos/05-producao-e-operacao/README.md)
- [Especialização: destilar a triagem num modelo pequeno](../projetos/07-especializacao-destilacao/README.md)

## Minhas notas

_Escreva aqui o que aprendeu ao aplicar este passo num projeto._
