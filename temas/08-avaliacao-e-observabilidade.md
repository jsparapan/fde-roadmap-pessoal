# Step 8 · Avaliação e observabilidade

**Por que importa para o FDE:** Evals são como o FDE prova valor, pega regressões e consegue a assinatura do go-live.

[← Todos os temas](README.md) · [Fluxo de trabalho](../fluxo/README.md)

<a id="llm-evaluation"></a>
### What is LLM Evaluation? `visto`

[Ler](https://outcomeschool.com/blog/llm-evaluation)

Métricas, benchmarks e métodos. A base para montar o golden dataset e o harness.

- **Onde estudar:** [M3 · Avaliação (evals)](../estudo/M03-avaliacao.md) (essencial)
- **Pré-requisitos:** [Precision/recall](01-ml-essencial.md#precision-recall)
- **Desbloqueia:** [LLM as judge](08-avaliacao-e-observabilidade.md#llm-as-judge), [RAG evaluation](08-avaliacao-e-observabilidade.md#rag-evaluation), [Agent evaluation](08-avaliacao-e-observabilidade.md#agent-evaluation), [Drift](08-avaliacao-e-observabilidade.md#drift), [LLMOps](12-system-design-e-infra.md#llmops), [Verificação do que o agente produz](15-ai-sdlc.md#sdlc-verificacao), [Medir o impacto real da IA](15-ai-sdlc.md#sdlc-medicao)
- **Usado no fluxo:** [02 · Descobrir o caso de uso](../fluxo/02-descobrir.md) (essencial), [05 · Desenhar os critérios de aceite](../fluxo/05-criterios-de-aceite.md) (essencial), [07 · Criar os evals](../fluxo/07-evals.md) (essencial), [11 · Fechar a aprovação de go-live](../fluxo/11-go-live.md) (essencial), [13 · Manter o agente](../fluxo/13-manter.md) (essencial)
- **Pratique em:** [Triagem de mensagens de clientes](../projetos/01-triagem-de-mensagens/README.md)

<a id="llm-as-judge"></a>
### What is LLM as a Judge? `visto`

[Ler](https://outcomeschool.com/blog/llm-as-a-judge)

Um modelo corrige outro usando uma rubrica. Para casos de julgamento onde não há resposta exata.

- **Onde estudar:** [M3 · Avaliação (evals)](../estudo/M03-avaliacao.md) (essencial)
- **Pré-requisitos:** [LLM evaluation](08-avaliacao-e-observabilidade.md#llm-evaluation)
- **Usado no fluxo:** [05 · Desenhar os critérios de aceite](../fluxo/05-criterios-de-aceite.md) (aprofundar), [07 · Criar os evals](../fluxo/07-evals.md) (essencial)
- **Pratique em:** [Agente de análise de reembolso (fluxo completo)](../projetos/04-agente-de-reembolso/README.md)

<a id="rag-evaluation"></a>
### How do you evaluate a RAG system? `visto`

[Ler](https://outcomeschool.com/blog/rag-evaluation)

Avaliar busca e resposta separadamente. Você viu RAGAS na trilha.

- **Onde estudar:** [M6 · RAG e dados estruturados](../estudo/M06-rag-e-dados.md) (essencial)
- **Pré-requisitos:** [LLM evaluation](08-avaliacao-e-observabilidade.md#llm-evaluation), [RAG](05-rag.md#rag)
- **Usado no fluxo:** [05 · Desenhar os critérios de aceite](../fluxo/05-criterios-de-aceite.md) (aprofundar), [07 · Criar os evals](../fluxo/07-evals.md) (essencial)
- **Pratique em:** [Assistente de políticas com RAG](../projetos/03-assistente-de-politicas-rag/README.md)

<a id="agent-evaluation"></a>
### How to Evaluate AI Agents?

[Ler](https://outcomeschool.com/blog/ai-agent-evaluation)

Avaliar resultado final e trajetória (ferramentas certas, ordem certa).

- **Onde estudar:** [M5 · Agentes, ferramentas e MCP](../estudo/M05-agentes-e-ferramentas.md) (essencial)
- **Pré-requisitos:** [LLM evaluation](08-avaliacao-e-observabilidade.md#llm-evaluation), [Agent loop](06-agentes-e-ferramentas.md#agent-loop)
- **Desbloqueia:** [Shadow deployment](12-system-design-e-infra.md#shadow-deployment), [Voice eval](13-agente-de-voz.md#voice-eval)
- **Usado no fluxo:** [05 · Desenhar os critérios de aceite](../fluxo/05-criterios-de-aceite.md) (essencial), [07 · Criar os evals](../fluxo/07-evals.md) (essencial), [10 · Rodar em modo sombra](../fluxo/10-modo-sombra.md) (essencial)
- **Pratique em:** [Analista de dados conversacional (text-to-SQL + MCP)](../projetos/02-analista-de-dados-conversacional/README.md), [Agente de análise de reembolso (fluxo completo)](../projetos/04-agente-de-reembolso/README.md)

<a id="observability"></a>
### What is AI Agent Observability? `visto`

[Ler](https://outcomeschool.com/blog/ai-agent-observability)

Traces, spans e métricas. Sem isso não dá para ler o que o agente fez nem fazer hillclimbing.

- **Onde estudar:** [M5 · Agentes, ferramentas e MCP](../estudo/M05-agentes-e-ferramentas.md) (essencial)
- **Pré-requisitos:** [Agent loop](06-agentes-e-ferramentas.md#agent-loop)
- **Desbloqueia:** [Shadow deployment](12-system-design-e-infra.md#shadow-deployment), [LLMOps](12-system-design-e-infra.md#llmops)
- **Usado no fluxo:** [04 · Desenhar a plataforma do agente](../fluxo/04-plataforma.md) (essencial), [08 · Hillclimbing nos evals](../fluxo/08-hillclimbing.md) (essencial), [10 · Rodar em modo sombra](../fluxo/10-modo-sombra.md) (essencial), [13 · Manter o agente](../fluxo/13-manter.md) (essencial)
- **Pratique em:** [Analista de dados conversacional (text-to-SQL + MCP)](../projetos/02-analista-de-dados-conversacional/README.md), [Agente de análise de reembolso (fluxo completo)](../projetos/04-agente-de-reembolso/README.md), [Produção e operação da plataforma Aurora](../projetos/05-producao-e-operacao/README.md)

<a id="drift"></a>
### How do data drift and concept drift differ?

[Ler](https://outcomeschool.com/blog/data-drift-vs-concept-drift)

Os dados mudam ou a regra muda. Explica por que o agente piora sozinho e por que monitorar sempre.

- **Onde estudar:** [M9 · Produção e system design](../estudo/M09-producao-e-system-design.md) (essencial)
- **Pré-requisitos:** [LLM evaluation](08-avaliacao-e-observabilidade.md#llm-evaluation)
- **Usado no fluxo:** [10 · Rodar em modo sombra](../fluxo/10-modo-sombra.md) (essencial), [13 · Manter o agente](../fluxo/13-manter.md) (essencial)
- **Pratique em:** [Produção e operação da plataforma Aurora](../projetos/05-producao-e-operacao/README.md)
