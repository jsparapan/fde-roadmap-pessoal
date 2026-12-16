# Passo 10 · Rodar em modo sombra

**Fase 3 · Construir, avaliar e provar em produção**

[← 09 Montar o ambiente de produção](09-ambiente-de-producao.md) · [Fluxo](README.md) · [11 Fechar a aprovação de go-live →](11-go-live.md)

> Ver o agente trabalhando em casos reais, sem agir, comparado ao processo atual.

## O que acontece

- O agente roda em casos reais ao lado do processo atual, sem que ninguém aja pelo que ele diz.
- SMEs avaliam o agente e o processo atual com a mesma rubrica.
- Erros do agente entram no golden dataset e o hillclimbing continua.
- Mede custo e latência reais e revela problemas de integração que o teste não pega. Entre no modo sombra o quanto antes.

## Entregáveis

- [ ] Comparativo agente vs processo atual na mesma rubrica
- [ ] Custo e latência por caso medidos em produção

## O que você precisa saber

**Essencial** (sem isso você trava neste passo):

- [Shadow deployment](../temas/12-system-design-e-infra.md#shadow-deployment): Rodar o novo sistema em paralelo sem agir. É exatamente o Passo 10 do fluxo.
- [Observability](../temas/08-avaliacao-e-observabilidade.md#observability) `visto`: Traces, spans e métricas. Sem isso não dá para ler o que o agente fez nem fazer hillclimbing.
- [Agent evaluation](../temas/08-avaliacao-e-observabilidade.md#agent-evaluation): Avaliar resultado final e trajetória (ferramentas certas, ordem certa).
- [Drift](../temas/08-avaliacao-e-observabilidade.md#drift): Os dados mudam ou a regra muda. Explica por que o agente piora sozinho e por que monitorar sempre.

**Para aprofundar** (quando o caso pedir):

- [LLM routing](../temas/03-escolha-de-modelo.md#llm-routing) `visto`
- [Prefill decode](../temas/10-latencia-e-custo.md#prefill-decode)
- [Inference optimization](../temas/10-latencia-e-custo.md#inference-optimization)
- [Custo e tokens de agentes de código](../temas/15-ai-sdlc.md#sdlc-custo)
- [Medir o impacto real da IA](../temas/15-ai-sdlc.md#sdlc-medicao)

## Autoavaliação: eu consigo...

- [ ] Montar um modo sombra que não interfere no processo atual.
- [ ] Apresentar ao cliente o comparativo com números.
- [ ] Calcular custo por caso a partir dos traces.

## Perguntas para fazer ao cliente

- Topa avaliar estes casos sem saber qual resposta veio do agente?

## Decisões que aparecem aqui

- [Está lento ou caro demais. O que fazer?](../caminhos/decisoes.md#d-latencia)

## Onde praticar

- [Agente de análise de reembolso (fluxo completo)](../projetos/04-agente-de-reembolso/README.md)
- [Produção e operação da plataforma Aurora](../projetos/05-producao-e-operacao/README.md)

## Minhas notas

_Escreva aqui o que aprendeu ao aplicar este passo num projeto._
