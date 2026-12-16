# P5 · Produção e operação da plataforma Aurora

**Nível:** Avançado · **Duração estimada:** 2–3 semanas

[← Projetos](../README.md)

**Antes de começar, termine:** [M9 · Produção e system design](../../estudo/M09-producao-e-system-design.md)

## O problema do cliente

A Aurora quer rodar os agentes P1, P2 e P4 numa plataforma única, com custo previsível, trocas de modelo seguras e alguém de plantão que não seja o construtor.

## A lição de FDE

Transformar projetos em plataforma compartilhada: gateway, roteamento de modelos, observabilidade, custo por caso, eval de regressão no CI e o "drill" de troca de modelo. Aqui sua experiência de analytics vira painel de operação.

## Passos do fluxo exercitados

- [04 · Desenhar a plataforma do agente](../../fluxo/04-plataforma.md)
- [09 · Montar o ambiente de produção](../../fluxo/09-ambiente-de-producao.md)
- [10 · Rodar em modo sombra](../../fluxo/10-modo-sombra.md)
- [12 · Planejar o rollout](../../fluxo/12-rollout.md)
- [13 · Manter o agente](../../fluxo/13-manter.md)

## Temas que você vai aplicar

[LLM gateway](../../temas/12-system-design-e-infra.md#llm-gateway), [LLM routing](../../temas/03-escolha-de-modelo.md#llm-routing) `visto`, [Prompt caching](../../temas/04-prompt-e-contexto.md#prompt-caching), [Semantic cache](../../temas/05-rag.md#semantic-cache), [Observability](../../temas/08-avaliacao-e-observabilidade.md#observability) `visto`, [Drift](../../temas/08-avaliacao-e-observabilidade.md#drift), [LLMOps](../../temas/12-system-design-e-infra.md#llmops), [Model serving](../../temas/12-system-design-e-infra.md#model-serving) `visto`, [Prefill decode](../../temas/10-latencia-e-custo.md#prefill-decode), [Inference optimization](../../temas/10-latencia-e-custo.md#inference-optimization), [Medir o impacto real da IA](../../temas/15-ai-sdlc.md#sdlc-medicao), [Custo e tokens de agentes de código](../../temas/15-ai-sdlc.md#sdlc-custo), [Software factories](../../temas/15-ai-sdlc.md#sdlc-fabrica)

## Dados

Traces e logs de custo gerados pelos projetos anteriores.

## Entregáveis

- [ ] Docker Compose com gateway, agentes, MCPs e observabilidade
- [ ] Roteamento: modelo pequeno para triagem, forte para reembolso
- [ ] Eval de regressão rodando no CI a cada mudança de prompt/ferramenta/modelo
- [ ] Painel: custo por caso, latência p50/p95, taxa de escalonamento, drift de classes
- [ ] Runbook com gatilho de rollback e um drill de troca de modelo documentado

## Roteiro de implementação

1. [ ] Padronizar tracing em todos os agentes com um id de caso.
2. [ ] Colocar um gateway na frente das chamadas de modelo (limites, chaves, logs de custo).
3. [ ] Ativar prompt caching e medir antes/depois.
4. [ ] Modelar os traces em tabelas analíticas e montar o painel de custo e qualidade.
5. [ ] Pipeline de CI que roda os evals de regressão e bloqueia merge se a nota cair.
6. [ ] Drill: trocar o modelo do P1 e do P4, provar com evals que nada piorou e registrar no runbook.
7. [ ] Simular um incidente (ferramenta fora do ar) e executar o rollback pelo runbook.
8. [ ] Medir o seu próprio AI SDLC: tempo de PR aberto até merge, retrabalho e custo de agentes de código nos projetos P0–P4, ligando cada número a um resultado (evite métricas de vaidade, lei de Goodhart).

## Pronto quando

- [ ] Troca de modelo feita como rotina, com evidência
- [ ] Painel responde "quanto custou cada caso ontem?"
- [ ] Rollback executado por roteiro

## Stack sugerida

Docker Compose, um gateway de LLM, OpenTelemetry ou ferramenta de observabilidade de LLM, GitHub Actions, DuckDB/dbt para o painel. (Sugestão; troque pelo que fizer sentido.)

## Extensões

- Alertas de drift automáticos.
- Semantic cache para perguntas repetidas do P2.

## Diário do projeto

| Data | Versão | Nota no eval | O que mudei | Próximo passo |
|---|---|---|---|---|
| | v1 | | | |
