# Step 7 · Engenharia agêntica e agentes de código

**Por que importa para o FDE:** O FDE precisa entregar protótipo em dias; isso exige boas práticas de construção e saber usar agentes de código.

[← Todos os temas](README.md) · [Fluxo de trabalho](../fluxo/README.md)

<a id="harness"></a>
### What is Harness Engineering?

[Ler](https://outcomeschool.com/blog/harness-engineering-in-ai)

Construir o "arnês" em volta do modelo: ferramentas, contexto, verificações. É onde mora a confiabilidade.

- **Onde estudar:** [M4 · Construir com agentes de código (AI SDLC)](../estudo/M04-construir-com-agentes-de-codigo.md) (essencial)
- **Pré-requisitos:** [Agent loop](06-agentes-e-ferramentas.md#agent-loop)
- **Desbloqueia:** [Qualidade embutida no harness](15-ai-sdlc.md#sdlc-harness-qualidade)
- **Usado no fluxo:** [06 · Construir o protótipo](../fluxo/06-prototipo.md) (essencial)
- **Pratique em:** [Sua bancada de engenharia agêntica](../projetos/00-bancada-de-engenharia-agentica/README.md)

<a id="loop-engineering"></a>
### What is Loop Engineering?

[Ler](https://outcomeschool.com/blog/what-is-loop-engineering)

Desenhar o ciclo do agente (quando parar, como se recuperar de erro).

- **Onde estudar:** [M5 · Agentes, ferramentas e MCP](../estudo/M05-agentes-e-ferramentas.md) (complementar)
- **Pré-requisitos:** [Agent loop](06-agentes-e-ferramentas.md#agent-loop)
- **Usado no fluxo:** [03 · Desenhar a arquitetura do agente](../fluxo/03-arquitetura-do-agente.md) (aprofundar), [08 · Hillclimbing nos evals](../fluxo/08-hillclimbing.md) (aprofundar)

<a id="graph-engineering"></a>
### What is Graph Engineering? `visto`

[Ler](https://outcomeschool.com/blog/what-is-graph-engineering)

Modelar o fluxo como grafo de estados. Útil quando partes do processo são determinísticas.

- **Onde estudar:** [M5 · Agentes, ferramentas e MCP](../estudo/M05-agentes-e-ferramentas.md) (complementar)
- **Pré-requisitos:** [Agent loop](06-agentes-e-ferramentas.md#agent-loop)
- **Desbloqueia:** [LangGraph](07-engenharia-agentica.md#langgraph)
- **Usado no fluxo:** [03 · Desenhar a arquitetura do agente](../fluxo/03-arquitetura-do-agente.md) (essencial)

<a id="langchain"></a>
### How does LangChain work? `visto`

[Ler](https://outcomeschool.com/blog/how-does-langchain-work)

Framework popular que você vai encontrar em clientes.

- **Onde estudar:** [M5 · Agentes, ferramentas e MCP](../estudo/M05-agentes-e-ferramentas.md) (complementar)
- **Usado no fluxo:** [06 · Construir o protótipo](../fluxo/06-prototipo.md) (aprofundar)

<a id="langgraph"></a>
### How does LangGraph work? `visto`

[Ler](https://outcomeschool.com/blog/how-does-langgraph-work)

Framework de grafos de estado para agentes. Você estudou na trilha.

- **Onde estudar:** [M5 · Agentes, ferramentas e MCP](../estudo/M05-agentes-e-ferramentas.md) (complementar)
- **Pré-requisitos:** [Graph engineering](07-engenharia-agentica.md#graph-engineering)
- **Usado no fluxo:** [06 · Construir o protótipo](../fluxo/06-prototipo.md) (aprofundar)

<a id="claude-code"></a>
### How does Claude Code work?

[Ler](https://outcomeschool.com/blog/how-does-claude-code-work)

Agente de código. No fluxo da Anthropic, ajuda a revisar rodadas de eval e propor correções.

- **Onde estudar:** [M4 · Construir com agentes de código (AI SDLC)](../estudo/M04-construir-com-agentes-de-codigo.md) (essencial)
- **Desbloqueia:** [Revisão de código na era agêntica](15-ai-sdlc.md#sdlc-revisao), [Sessões paralelas e controle de versão](15-ai-sdlc.md#sdlc-paralelismo)
- **Usado no fluxo:** [06 · Construir o protótipo](../fluxo/06-prototipo.md) (essencial), [08 · Hillclimbing nos evals](../fluxo/08-hillclimbing.md) (essencial)
- **Pratique em:** [Sua bancada de engenharia agêntica](../projetos/00-bancada-de-engenharia-agentica/README.md)

<a id="cursor"></a>
### How does Cursor work?

[Ler](https://outcomeschool.com/blog/how-does-cursor-work)

IDE com agente de código. Outra forma de acelerar protótipos.

- **Onde estudar:** [M4 · Construir com agentes de código (AI SDLC)](../estudo/M04-construir-com-agentes-de-codigo.md) (complementar)
- **Usado no fluxo:** [06 · Construir o protótipo](../fluxo/06-prototipo.md) (aprofundar)
