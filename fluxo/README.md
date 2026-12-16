# Fluxo de trabalho do FDE

> Este é o fechamento do plano de estudo ([M10 · Fechamento: o fluxo do FDE](../estudo/M10-o-fluxo-do-fde.md)). Estude os módulos antes; aqui você junta tudo no método usado em projetos reais. Também serve como guia quando você estiver num projeto de verdade.

Os 13 passos do método que os FDEs da Anthropic usam para levar um agente da ideia à produção ([artigo original](https://claude.com/resources/articles/how-anthropics-engineers-turn-ideas-into-ai-agents)). Este é o eixo do repositório: cada passo diz o que acontece, o que você entrega, o que precisa saber (com links para os temas), como se autoavaliar, que perguntas fazer ao cliente, quais decisões aparecem e em qual projeto você pratica.

```mermaid
flowchart LR
  subgraph F0["Fase 1 · Priorizar"]
    P1["01 Priorizar o caso de uso"]
  end
  subgraph F1["Fase 2 · Descobrir e desenhar"]
    P2["02 Descobrir o caso de uso"]
    P3["03 Desenhar a arquitetura do agente"]
    P4["04 Desenhar a plataforma do agente"]
    P5["05 Desenhar os critérios de aceite"]
  end
  subgraph F2["Fase 3 · Construir, avaliar e provar em produção"]
    P6["06 Construir o protótipo"]
    P7["07 Criar os evals"]
    P8["08 Hillclimbing nos evals"]
    P9["09 Montar o ambiente de produção"]
    P10["10 Rodar em modo sombra"]
  end
  subgraph F3["Fase 4 · Go-live"]
    P11["11 Fechar a aprovação de go-live"]
  end
  subgraph F4["Fase 5 · Sustentar"]
    P12["12 Planejar o rollout"]
    P13["13 Manter o agente"]
  end
  P1 --> P2 --> P3 --> P4 --> P5 --> P6 --> P7 --> P8 --> P9 --> P10 --> P11 --> P12 --> P13
  P10 -. erros viram casos .-> P7
  P13 -. regressão e novos casos .-> P7
  click P1 "01-priorizar.md"
  click P2 "02-descobrir.md"
  click P3 "03-arquitetura-do-agente.md"
  click P4 "04-plataforma.md"
  click P5 "05-criterios-de-aceite.md"
  click P6 "06-prototipo.md"
  click P7 "07-evals.md"
  click P8 "08-hillclimbing.md"
  click P9 "09-ambiente-de-producao.md"
  click P10 "10-modo-sombra.md"
  click P11 "11-go-live.md"
  click P12 "12-rollout.md"
  click P13 "13-manter.md"
```

| Passo | Fase | Essencial saber | Decisões | Pratique em |
|---|---|---|---|---|
| [01 · Priorizar o caso de uso](01-priorizar.md) | Priorizar | 9 temas | [Isso precisa mesmo de um agente?](../caminhos/decisoes.md#d-agente) | P1, P4 |
| [02 · Descobrir o caso de uso](02-descobrir.md) | Descobrir e desenhar | 6 temas | [Como o modelo vai saber o que o cliente sabe?](../caminhos/decisoes.md#d-conhecimento) | P1, P2, P4 |
| [03 · Desenhar a arquitetura do agente](03-arquitetura-do-agente.md) | Descobrir e desenhar | 9 temas | [Workflow, agente único ou subagentes?](../caminhos/decisoes.md#d-arquitetura), [O sistema do cliente não tem API boa. E agora?](../caminhos/decisoes.md#d-legado) | P2, P4 |
| [04 · Desenhar a plataforma do agente](04-plataforma.md) | Descobrir e desenhar | 9 temas | [Onde o agente roda?](../caminhos/decisoes.md#d-hospedagem), [O sistema do cliente não tem API boa. E agora?](../caminhos/decisoes.md#d-legado) | P2, P4, P5 |
| [05 · Desenhar os critérios de aceite](05-criterios-de-aceite.md) | Descobrir e desenhar | 6 temas | — | P1, P4 |
| [06 · Construir o protótipo](06-prototipo.md) | Construir, avaliar e provar em produção | 12 temas | [Como o modelo vai saber o que o cliente sabe?](../caminhos/decisoes.md#d-conhecimento), [Qual estratégia de busca usar no RAG?](../caminhos/decisoes.md#d-retrieval), [Qual modelo usar?](../caminhos/decisoes.md#d-modelo) | P1, P2, P3, P4 |
| [07 · Criar os evals](07-evals.md) | Construir, avaliar e provar em produção | 7 temas | — | P1, P2, P3, P4 |
| [08 · Hillclimbing nos evals](08-hillclimbing.md) | Construir, avaliar e provar em produção | 9 temas | [O eval não sobe. Onde mexer?](../caminhos/decisoes.md#d-eval-falhando) | P1, P2, P3, P4 |
| [09 · Montar o ambiente de produção](09-ambiente-de-producao.md) | Construir, avaliar e provar em produção | 7 temas | [Está lento ou caro demais. O que fazer?](../caminhos/decisoes.md#d-latencia) | P4, P5 |
| [10 · Rodar em modo sombra](10-modo-sombra.md) | Construir, avaliar e provar em produção | 4 temas | [Está lento ou caro demais. O que fazer?](../caminhos/decisoes.md#d-latencia) | P4, P5 |
| [11 · Fechar a aprovação de go-live](11-go-live.md) | Go-live | 3 temas | — | P4 |
| [12 · Planejar o rollout](12-rollout.md) | Sustentar | 3 temas | [Como ligar o agente em produção?](../caminhos/decisoes.md#d-rollout) | P4, P5 |
| [13 · Manter o agente](13-manter.md) | Sustentar | 5 temas | [Está lento ou caro demais. O que fazer?](../caminhos/decisoes.md#d-latencia) | P5, P7 |

**Ideia central do artigo:** o protótipo sai em dias; o que atrasa é o entorno (acessos, ambientes, agenda dos especialistas, escopo e aprovações). Por isso pedidos de acesso e revisões começam no dia 1, e os critérios de aceite são combinados antes de construir.
