# Step 6 · Agentes e integração de ferramentas

**Por que importa para o FDE:** É quando o LLM deixa de só responder e passa a trabalhar dentro dos sistemas do cliente.

[← Todos os temas](README.md) · [Fluxo de trabalho](../fluxo/README.md)

<a id="ai-agent"></a>
### What is an AI Agent? How It Works `visto`

[Ler](https://outcomeschool.com/blog/ai-agent)

Um LLM que decide, num loop, quais ferramentas usar até concluir uma tarefa.

- **Onde estudar:** [M5 · Agentes, ferramentas e MCP](../estudo/M05-agentes-e-ferramentas.md) (essencial)
- **Pré-requisitos:** [Function calling](06-agentes-e-ferramentas.md#function-calling)
- **Desbloqueia:** [Agent loop](06-agentes-e-ferramentas.md#agent-loop)
- **Pratique em:** [Agente de análise de reembolso (fluxo completo)](../projetos/04-agente-de-reembolso/README.md)

<a id="agentic-vs-generative"></a>
### What is Agentic AI? Agentic AI vs Generative AI Explained `visto`

[Ler](https://outcomeschool.com/blog/agentic-ai-vs-generative-ai)

Gerar conteúdo vs executar tarefas. Ajuda a calibrar a expectativa do cliente.

- **Onde estudar:** [M5 · Agentes, ferramentas e MCP](../estudo/M05-agentes-e-ferramentas.md) (complementar)
- **Usado no fluxo:** [01 · Priorizar o caso de uso](../fluxo/01-priorizar.md) (aprofundar)

<a id="llm-vs-agent"></a>
### LLM vs AI Agent `visto`

[Ler](https://outcomeschool.com/blog/llm-vs-ai-agent)

Quando uma chamada basta e quando precisa de agente. É o Portão 1 do fluxo.

- **Onde estudar:** [M5 · Agentes, ferramentas e MCP](../estudo/M05-agentes-e-ferramentas.md) (essencial)
- **Usado no fluxo:** [01 · Priorizar o caso de uso](../fluxo/01-priorizar.md) (essencial)
- **Pratique em:** [Triagem de mensagens de clientes](../projetos/01-triagem-de-mensagens/README.md)

<a id="agent-vs-chatbot"></a>
### AI Agent vs Chatbot

[Ler](https://outcomeschool.com/blog/ai-agent-vs-chatbot)

Conversar vs agir. Muitos pedidos de "chatbot" são na verdade agentes, e vice-versa.

- **Onde estudar:** [M5 · Agentes, ferramentas e MCP](../estudo/M05-agentes-e-ferramentas.md) (complementar)
- **Usado no fluxo:** [01 · Priorizar o caso de uso](../fluxo/01-priorizar.md) (essencial)

<a id="function-calling"></a>
### How does Function Calling work in LLMs? `visto`

[Ler](https://outcomeschool.com/blog/how-does-function-calling-work-in-llms)

O modelo pede para chamar uma função com argumentos estruturados. É a base de toda ferramenta.

- **Onde estudar:** [M5 · Agentes, ferramentas e MCP](../estudo/M05-agentes-e-ferramentas.md) (essencial)
- **Pré-requisitos:** [Prompt engineering](04-prompt-e-contexto.md#prompt-engineering)
- **Desbloqueia:** [Constrained decoding](06-agentes-e-ferramentas.md#constrained-decoding), [AI agent](06-agentes-e-ferramentas.md#ai-agent), [MCP](06-agentes-e-ferramentas.md#mcp), [Prompt injection](09-seguranca-e-confianca.md#prompt-injection), [Voice function calling](13-agente-de-voz.md#voice-function-calling)
- **Usado no fluxo:** [04 · Desenhar a plataforma do agente](../fluxo/04-plataforma.md) (essencial), [06 · Construir o protótipo](../fluxo/06-prototipo.md) (essencial)
- **Pratique em:** [Analista de dados conversacional (text-to-SQL + MCP)](../projetos/02-analista-de-dados-conversacional/README.md)

<a id="constrained-decoding"></a>
### How does Constrained Decoding work?

[Ler](https://outcomeschool.com/blog/constrained-decoding)

Forçar a saída a seguir um schema. Garante saída estruturada e verificável.

- **Onde estudar:** [M5 · Agentes, ferramentas e MCP](../estudo/M05-agentes-e-ferramentas.md) (essencial)
- **Pré-requisitos:** [Function calling](06-agentes-e-ferramentas.md#function-calling)
- **Desbloqueia:** [Text-to-SQL](05-rag.md#text-to-sql)
- **Usado no fluxo:** [04 · Desenhar a plataforma do agente](../fluxo/04-plataforma.md) (essencial)
- **Pratique em:** [Triagem de mensagens de clientes](../projetos/01-triagem-de-mensagens/README.md), [Agente de análise de reembolso (fluxo completo)](../projetos/04-agente-de-reembolso/README.md)

<a id="agent-loop"></a>
### What is an AI Agent Loop? `visto`

[Ler](https://outcomeschool.com/blog/ai-agent-loop)

Pensar, agir, observar, repetir. Entender o loop é entender os traces que você vai ler no hillclimbing.

- **Onde estudar:** [M5 · Agentes, ferramentas e MCP](../estudo/M05-agentes-e-ferramentas.md) (essencial)
- **Pré-requisitos:** [AI agent](06-agentes-e-ferramentas.md#ai-agent)
- **Desbloqueia:** [Agentic RAG](05-rag.md#agentic-rag), [ReAct](06-agentes-e-ferramentas.md#react), [Plan execute](06-agentes-e-ferramentas.md#plan-execute), [Reflection](06-agentes-e-ferramentas.md#reflection), [Human-in-the-loop](06-agentes-e-ferramentas.md#hitl), [Agent memory](06-agentes-e-ferramentas.md#agent-memory), [Computer use](06-agentes-e-ferramentas.md#computer-use), [Harness](07-engenharia-agentica.md#harness), [Loop engineering](07-engenharia-agentica.md#loop-engineering), [Graph engineering](07-engenharia-agentica.md#graph-engineering), [Agent evaluation](08-avaliacao-e-observabilidade.md#agent-evaluation), [Observability](08-avaliacao-e-observabilidade.md#observability)
- **Usado no fluxo:** [03 · Desenhar a arquitetura do agente](../fluxo/03-arquitetura-do-agente.md) (essencial), [08 · Hillclimbing nos evals](../fluxo/08-hillclimbing.md) (essencial)
- **Pratique em:** [Analista de dados conversacional (text-to-SQL + MCP)](../projetos/02-analista-de-dados-conversacional/README.md), [Agente de análise de reembolso (fluxo completo)](../projetos/04-agente-de-reembolso/README.md)

<a id="react"></a>
### What is a ReAct Agent? `visto`

[Ler](https://outcomeschool.com/blog/react-agent)

Raciocínio intercalado com ações. O padrão mais comum.

- **Onde estudar:** [M5 · Agentes, ferramentas e MCP](../estudo/M05-agentes-e-ferramentas.md) (essencial)
- **Pré-requisitos:** [Agent loop](06-agentes-e-ferramentas.md#agent-loop)
- **Desbloqueia:** [Multi agent](06-agentes-e-ferramentas.md#multi-agent)
- **Usado no fluxo:** [03 · Desenhar a arquitetura do agente](../fluxo/03-arquitetura-do-agente.md) (essencial)
- **Pratique em:** [Analista de dados conversacional (text-to-SQL + MCP)](../projetos/02-analista-de-dados-conversacional/README.md), [Agente de análise de reembolso (fluxo completo)](../projetos/04-agente-de-reembolso/README.md)

<a id="plan-execute"></a>
### What is a Plan-and-Execute Agent?

[Ler](https://outcomeschool.com/blog/plan-and-execute-agent)

Planejar tudo antes e executar depois. Mais previsível em processos longos.

- **Onde estudar:** [M5 · Agentes, ferramentas e MCP](../estudo/M05-agentes-e-ferramentas.md) (complementar)
- **Pré-requisitos:** [Agent loop](06-agentes-e-ferramentas.md#agent-loop)
- **Desbloqueia:** [Spec-driven development e planos](15-ai-sdlc.md#sdlc-sdd)
- **Usado no fluxo:** [03 · Desenhar a arquitetura do agente](../fluxo/03-arquitetura-do-agente.md) (essencial)

<a id="reflection"></a>
### What is a Reflection Agent?

[Ler](https://outcomeschool.com/blog/reflection-agent)

O agente revisa o próprio trabalho. Uma forma automática de maker-checker.

- **Onde estudar:** [M5 · Agentes, ferramentas e MCP](../estudo/M05-agentes-e-ferramentas.md) (complementar)
- **Pré-requisitos:** [Agent loop](06-agentes-e-ferramentas.md#agent-loop)
- **Usado no fluxo:** [03 · Desenhar a arquitetura do agente](../fluxo/03-arquitetura-do-agente.md) (aprofundar), [08 · Hillclimbing nos evals](../fluxo/08-hillclimbing.md) (aprofundar)
- **Pratique em:** [Agente de análise de reembolso (fluxo completo)](../projetos/04-agente-de-reembolso/README.md)

<a id="hitl"></a>
### How do Human-in-the-Loop agents work? `visto`

[Ler](https://outcomeschool.com/blog/human-in-the-loop-agents)

Pausar para aprovação humana em ações de risco ou irreversíveis. Obrigatório em setor regulado.

- **Onde estudar:** [M5 · Agentes, ferramentas e MCP](../estudo/M05-agentes-e-ferramentas.md) (essencial)
- **Pré-requisitos:** [Agent loop](06-agentes-e-ferramentas.md#agent-loop)
- **Desbloqueia:** [Call transfer](13-agente-de-voz.md#call-transfer)
- **Usado no fluxo:** [03 · Desenhar a arquitetura do agente](../fluxo/03-arquitetura-do-agente.md) (essencial), [05 · Desenhar os critérios de aceite](../fluxo/05-criterios-de-aceite.md) (essencial), [12 · Planejar o rollout](../fluxo/12-rollout.md) (essencial)
- **Pratique em:** [Agente de análise de reembolso (fluxo completo)](../projetos/04-agente-de-reembolso/README.md)

<a id="agent-memory"></a>
### How does AI Agent Memory work? `visto`

[Ler](https://outcomeschool.com/blog/ai-agent-memory)

Memória de curto e longo prazo do agente. Importa em agentes que acompanham casos por dias.

- **Onde estudar:** [M5 · Agentes, ferramentas e MCP](../estudo/M05-agentes-e-ferramentas.md) (complementar)
- **Pré-requisitos:** [Agent loop](06-agentes-e-ferramentas.md#agent-loop)
- **Usado no fluxo:** [03 · Desenhar a arquitetura do agente](../fluxo/03-arquitetura-do-agente.md) (aprofundar)

<a id="chatgpt-memory"></a>
### How does ChatGPT remember you?

[Ler](https://outcomeschool.com/blog/how-does-chatgpt-remember-you)

Um exemplo concreto de memória em produto. Leitura leve.

- **Onde estudar:** [M5 · Agentes, ferramentas e MCP](../estudo/M05-agentes-e-ferramentas.md) (complementar)

<a id="mcp"></a>
### What is MCP (Model Context Protocol)? `visto`

[Ler](https://outcomeschool.com/blog/what-is-mcp-model-context-protocol)

Protocolo padrão para ligar agentes a sistemas. No fluxo da Anthropic, um servidor MCP por sistema do cliente.

- **Onde estudar:** [M5 · Agentes, ferramentas e MCP](../estudo/M05-agentes-e-ferramentas.md) (essencial)
- **Pré-requisitos:** [Function calling](06-agentes-e-ferramentas.md#function-calling)
- **Desbloqueia:** [MCP vs API](06-agentes-e-ferramentas.md#mcp-vs-api), [Agent skills](06-agentes-e-ferramentas.md#agent-skills), [Agent security](09-seguranca-e-confianca.md#agent-security), [Entender bases de código e legado](15-ai-sdlc.md#sdlc-conhecimento-codigo)
- **Usado no fluxo:** [04 · Desenhar a plataforma do agente](../fluxo/04-plataforma.md) (essencial)
- **Pratique em:** [Analista de dados conversacional (text-to-SQL + MCP)](../projetos/02-analista-de-dados-conversacional/README.md), [Agente de análise de reembolso (fluxo completo)](../projetos/04-agente-de-reembolso/README.md)

<a id="mcp-vs-api"></a>
### MCP vs API

[Ler](https://outcomeschool.com/blog/mcp-vs-api)

Por que não expor a API crua: ferramentas devem ser desenhadas por tarefa, não por endpoint.

- **Onde estudar:** [M5 · Agentes, ferramentas e MCP](../estudo/M05-agentes-e-ferramentas.md) (essencial)
- **Pré-requisitos:** [MCP](06-agentes-e-ferramentas.md#mcp)
- **Usado no fluxo:** [04 · Desenhar a plataforma do agente](../fluxo/04-plataforma.md) (essencial)
- **Pratique em:** [Analista de dados conversacional (text-to-SQL + MCP)](../projetos/02-analista-de-dados-conversacional/README.md), [Agente de análise de reembolso (fluxo completo)](../projetos/04-agente-de-reembolso/README.md)

<a id="agent-skills"></a>
### What are Agent Skills? `visto`

[Ler](https://outcomeschool.com/blog/what-are-agent-skills)

Pacotes de instruções e scripts que o agente carrega quando precisa. Uma das peças que você ajusta no hillclimbing.

- **Onde estudar:** [M5 · Agentes, ferramentas e MCP](../estudo/M05-agentes-e-ferramentas.md) (essencial)
- **Pré-requisitos:** [MCP](06-agentes-e-ferramentas.md#mcp)
- **Desbloqueia:** [Skills, mods e plugins](15-ai-sdlc.md#sdlc-skills-mods)
- **Usado no fluxo:** [04 · Desenhar a plataforma do agente](../fluxo/04-plataforma.md) (essencial)
- **Pratique em:** [Sua bancada de engenharia agêntica](../projetos/00-bancada-de-engenharia-agentica/README.md), [Agente de análise de reembolso (fluxo completo)](../projetos/04-agente-de-reembolso/README.md)

<a id="okf"></a>
### What is OKF (Open Knowledge Format)?

[Ler](https://outcomeschool.com/blog/what-is-okf-open-knowledge-format)

Formato aberto para conhecimento consumido por agentes. Leitura de atualização.

- **Onde estudar:** [M5 · Agentes, ferramentas e MCP](../estudo/M05-agentes-e-ferramentas.md) (complementar)

<a id="multi-agent"></a>
### What are Multi-Agent Systems? `visto`

[Ler](https://outcomeschool.com/blog/multi-agent-systems)

Vários agentes colaborando. Só use quando um agente com boas ferramentas não basta.

- **Onde estudar:** [M5 · Agentes, ferramentas e MCP](../estudo/M05-agentes-e-ferramentas.md) (complementar)
- **Pré-requisitos:** [ReAct](06-agentes-e-ferramentas.md#react)
- **Desbloqueia:** [Subagents](06-agentes-e-ferramentas.md#subagents), [Agent communication](06-agentes-e-ferramentas.md#agent-communication), [Orchestration](06-agentes-e-ferramentas.md#orchestration)
- **Usado no fluxo:** [03 · Desenhar a arquitetura do agente](../fluxo/03-arquitetura-do-agente.md) (aprofundar)

<a id="subagents"></a>
### What are AI SubAgents? `visto`

[Ler](https://outcomeschool.com/blog/ai-subagents)

Um agente principal delega partes a subagentes com contexto limpo. Decisão de arquitetura do Passo 03.

- **Onde estudar:** [M5 · Agentes, ferramentas e MCP](../estudo/M05-agentes-e-ferramentas.md) (complementar)
- **Pré-requisitos:** [Multi agent](06-agentes-e-ferramentas.md#multi-agent)
- **Desbloqueia:** [Deep research](06-agentes-e-ferramentas.md#deep-research)
- **Usado no fluxo:** [03 · Desenhar a arquitetura do agente](../fluxo/03-arquitetura-do-agente.md) (essencial)
- **Pratique em:** [Agente de análise de reembolso (fluxo completo)](../projetos/04-agente-de-reembolso/README.md)

<a id="agent-communication"></a>
### How AI Agents Communicate

[Ler](https://outcomeschool.com/blog/how-ai-agents-communicate)

Como agentes trocam mensagens e estado.

- **Onde estudar:** [M5 · Agentes, ferramentas e MCP](../estudo/M05-agentes-e-ferramentas.md) (complementar)
- **Pré-requisitos:** [Multi agent](06-agentes-e-ferramentas.md#multi-agent)
- **Desbloqueia:** [A2A](06-agentes-e-ferramentas.md#a2a)

<a id="a2a"></a>
### How does the Agent-to-Agent (A2A) Protocol work?

[Ler](https://outcomeschool.com/blog/agent-to-agent-protocol-a2a)

Protocolo para agentes de sistemas diferentes conversarem. Relevante em empresas com vários fornecedores.

- **Onde estudar:** [M5 · Agentes, ferramentas e MCP](../estudo/M05-agentes-e-ferramentas.md) (complementar)
- **Pré-requisitos:** [Agent communication](06-agentes-e-ferramentas.md#agent-communication)
- **Usado no fluxo:** [03 · Desenhar a arquitetura do agente](../fluxo/03-arquitetura-do-agente.md) (aprofundar)

<a id="orchestration"></a>
### What is AI Orchestration? `visto`

[Ler](https://outcomeschool.com/blog/ai-orchestration)

Coordenar modelos, ferramentas e passos num fluxo confiável.

- **Onde estudar:** [M5 · Agentes, ferramentas e MCP](../estudo/M05-agentes-e-ferramentas.md) (complementar)
- **Pré-requisitos:** [Multi agent](06-agentes-e-ferramentas.md#multi-agent)
- **Usado no fluxo:** [03 · Desenhar a arquitetura do agente](../fluxo/03-arquitetura-do-agente.md) (aprofundar)

<a id="computer-use"></a>
### How do Computer-Use Agents work?

[Ler](https://outcomeschool.com/blog/how-do-computer-use-agents-work)

Agentes que operam telas como uma pessoa. Saída para sistemas legados sem API.

- **Onde estudar:** [M5 · Agentes, ferramentas e MCP](../estudo/M05-agentes-e-ferramentas.md) (complementar)
- **Pré-requisitos:** [Agent loop](06-agentes-e-ferramentas.md#agent-loop)
- **Desbloqueia:** [Browser agents](06-agentes-e-ferramentas.md#browser-agents)
- **Usado no fluxo:** [03 · Desenhar a arquitetura do agente](../fluxo/03-arquitetura-do-agente.md) (aprofundar)

<a id="browser-agents"></a>
### How do Browser Agents work?

[Ler](https://outcomeschool.com/blog/how-do-browser-agents-work)

Agentes que navegam na web. Mesmo papel do anterior para sistemas web.

- **Onde estudar:** [M5 · Agentes, ferramentas e MCP](../estudo/M05-agentes-e-ferramentas.md) (complementar)
- **Pré-requisitos:** [Computer use](06-agentes-e-ferramentas.md#computer-use)

<a id="deep-research"></a>
### How does a deep research agent work? `visto`

[Ler](https://outcomeschool.com/blog/deep-research-agent)

Agente que busca, lê e sintetiza muitas fontes. Bom exemplo de orquestração com subagentes.

- **Onde estudar:** [M5 · Agentes, ferramentas e MCP](../estudo/M05-agentes-e-ferramentas.md) (complementar)
- **Pré-requisitos:** [Subagents](06-agentes-e-ferramentas.md#subagents)
- **Usado no fluxo:** [03 · Desenhar a arquitetura do agente](../fluxo/03-arquitetura-do-agente.md) (aprofundar)
