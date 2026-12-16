# M5 · Agentes, ferramentas e MCP

**Duração:** 2 semanas

[← M4](M04-construir-com-agentes-de-codigo.md) · [Plano](README.md) · [M6 →](M06-rag-e-dados.md)

> Entender e construir o núcleo do que um FDE entrega: um LLM que usa ferramentas num loop para concluir tarefas dentro dos sistemas do cliente.

## Temas essenciais

- [ ] [LLM vs agent](../temas/06-agentes-e-ferramentas.md#llm-vs-agent) `visto`: Quando uma chamada basta e quando precisa de agente. É o Portão 1 do fluxo. · [ler](https://outcomeschool.com/blog/llm-vs-ai-agent)
- [ ] [AI agent](../temas/06-agentes-e-ferramentas.md#ai-agent) `visto`: Um LLM que decide, num loop, quais ferramentas usar até concluir uma tarefa. · [ler](https://outcomeschool.com/blog/ai-agent)
- [ ] [Function calling](../temas/06-agentes-e-ferramentas.md#function-calling) `visto`: O modelo pede para chamar uma função com argumentos estruturados. É a base de toda ferramenta. · [ler](https://outcomeschool.com/blog/how-does-function-calling-work-in-llms)
- [ ] [Constrained decoding](../temas/06-agentes-e-ferramentas.md#constrained-decoding): Forçar a saída a seguir um schema. Garante saída estruturada e verificável. · [ler](https://outcomeschool.com/blog/constrained-decoding)
- [ ] [Agent loop](../temas/06-agentes-e-ferramentas.md#agent-loop) `visto`: Pensar, agir, observar, repetir. Entender o loop é entender os traces que você vai ler no hillclimbing. · [ler](https://outcomeschool.com/blog/ai-agent-loop)
- [ ] [ReAct](../temas/06-agentes-e-ferramentas.md#react) `visto`: Raciocínio intercalado com ações. O padrão mais comum. · [ler](https://outcomeschool.com/blog/react-agent)
- [ ] [Human-in-the-loop](../temas/06-agentes-e-ferramentas.md#hitl) `visto`: Pausar para aprovação humana em ações de risco ou irreversíveis. Obrigatório em setor regulado. · [ler](https://outcomeschool.com/blog/human-in-the-loop-agents)
- [ ] [MCP](../temas/06-agentes-e-ferramentas.md#mcp) `visto`: Protocolo padrão para ligar agentes a sistemas. No fluxo da Anthropic, um servidor MCP por sistema do cliente. · [ler](https://outcomeschool.com/blog/what-is-mcp-model-context-protocol)
- [ ] [MCP vs API](../temas/06-agentes-e-ferramentas.md#mcp-vs-api): Por que não expor a API crua: ferramentas devem ser desenhadas por tarefa, não por endpoint. · [ler](https://outcomeschool.com/blog/mcp-vs-api)
- [ ] [Agent skills](../temas/06-agentes-e-ferramentas.md#agent-skills) `visto`: Pacotes de instruções e scripts que o agente carrega quando precisa. Uma das peças que você ajusta no hillclimbing. · [ler](https://outcomeschool.com/blog/what-are-agent-skills)
- [ ] [Agent evaluation](../temas/08-avaliacao-e-observabilidade.md#agent-evaluation): Avaliar resultado final e trajetória (ferramentas certas, ordem certa). · [ler](https://outcomeschool.com/blog/ai-agent-evaluation)
- [ ] [Observability](../temas/08-avaliacao-e-observabilidade.md#observability) `visto`: Traces, spans e métricas. Sem isso não dá para ler o que o agente fez nem fazer hillclimbing. · [ler](https://outcomeschool.com/blog/ai-agent-observability)

## Complementares (quando sobrar tempo ou o assunto pedir)

- [ ] [Agentic vs generative](../temas/06-agentes-e-ferramentas.md#agentic-vs-generative) `visto`: Gerar conteúdo vs executar tarefas. Ajuda a calibrar a expectativa do cliente. · [ler](https://outcomeschool.com/blog/agentic-ai-vs-generative-ai)
- [ ] [Agent vs chatbot](../temas/06-agentes-e-ferramentas.md#agent-vs-chatbot): Conversar vs agir. Muitos pedidos de "chatbot" são na verdade agentes, e vice-versa. · [ler](https://outcomeschool.com/blog/ai-agent-vs-chatbot)
- [ ] [Plan execute](../temas/06-agentes-e-ferramentas.md#plan-execute): Planejar tudo antes e executar depois. Mais previsível em processos longos. · [ler](https://outcomeschool.com/blog/plan-and-execute-agent)
- [ ] [Reflection](../temas/06-agentes-e-ferramentas.md#reflection): O agente revisa o próprio trabalho. Uma forma automática de maker-checker. · [ler](https://outcomeschool.com/blog/reflection-agent)
- [ ] [Agent memory](../temas/06-agentes-e-ferramentas.md#agent-memory) `visto`: Memória de curto e longo prazo do agente. Importa em agentes que acompanham casos por dias. · [ler](https://outcomeschool.com/blog/ai-agent-memory)
- [ ] [Chatgpt memory](../temas/06-agentes-e-ferramentas.md#chatgpt-memory): Um exemplo concreto de memória em produto. Leitura leve. · [ler](https://outcomeschool.com/blog/how-does-chatgpt-remember-you)
- [ ] [OKF](../temas/06-agentes-e-ferramentas.md#okf): Formato aberto para conhecimento consumido por agentes. Leitura de atualização. · [ler](https://outcomeschool.com/blog/what-is-okf-open-knowledge-format)
- [ ] [Multi agent](../temas/06-agentes-e-ferramentas.md#multi-agent) `visto`: Vários agentes colaborando. Só use quando um agente com boas ferramentas não basta. · [ler](https://outcomeschool.com/blog/multi-agent-systems)
- [ ] [Subagents](../temas/06-agentes-e-ferramentas.md#subagents) `visto`: Um agente principal delega partes a subagentes com contexto limpo. Decisão de arquitetura do Passo 03. · [ler](https://outcomeschool.com/blog/ai-subagents)
- [ ] [Agent communication](../temas/06-agentes-e-ferramentas.md#agent-communication): Como agentes trocam mensagens e estado. · [ler](https://outcomeschool.com/blog/how-ai-agents-communicate)
- [ ] [A2A](../temas/06-agentes-e-ferramentas.md#a2a): Protocolo para agentes de sistemas diferentes conversarem. Relevante em empresas com vários fornecedores. · [ler](https://outcomeschool.com/blog/agent-to-agent-protocol-a2a)
- [ ] [Orchestration](../temas/06-agentes-e-ferramentas.md#orchestration) `visto`: Coordenar modelos, ferramentas e passos num fluxo confiável. · [ler](https://outcomeschool.com/blog/ai-orchestration)
- [ ] [Computer use](../temas/06-agentes-e-ferramentas.md#computer-use): Agentes que operam telas como uma pessoa. Saída para sistemas legados sem API. · [ler](https://outcomeschool.com/blog/how-do-computer-use-agents-work)
- [ ] [Browser agents](../temas/06-agentes-e-ferramentas.md#browser-agents): Agentes que navegam na web. Mesmo papel do anterior para sistemas web. · [ler](https://outcomeschool.com/blog/how-do-browser-agents-work)
- [ ] [Deep research](../temas/06-agentes-e-ferramentas.md#deep-research) `visto`: Agente que busca, lê e sintetiza muitas fontes. Bom exemplo de orquestração com subagentes. · [ler](https://outcomeschool.com/blog/deep-research-agent)
- [ ] [Loop engineering](../temas/07-engenharia-agentica.md#loop-engineering): Desenhar o ciclo do agente (quando parar, como se recuperar de erro). · [ler](https://outcomeschool.com/blog/what-is-loop-engineering)
- [ ] [Graph engineering](../temas/07-engenharia-agentica.md#graph-engineering) `visto`: Modelar o fluxo como grafo de estados. Útil quando partes do processo são determinísticas. · [ler](https://outcomeschool.com/blog/what-is-graph-engineering)
- [ ] [LangChain](../temas/07-engenharia-agentica.md#langchain) `visto`: Framework popular que você vai encontrar em clientes. · [ler](https://outcomeschool.com/blog/how-does-langchain-work)
- [ ] [LangGraph](../temas/07-engenharia-agentica.md#langgraph) `visto`: Framework de grafos de estado para agentes. Você estudou na trilha. · [ler](https://outcomeschool.com/blog/how-does-langgraph-work)

## Exercício

Construa um agente com duas ferramentas (consultar um pedido num CSV da Olist e calcular o prazo de entrega) usando function calling. Depois exponha as mesmas ferramentas como um servidor MCP. Leia o trace de uma execução e descreva cada volta do loop.

## Autoavaliação: eu consigo...

- [ ] Dizer quando um caso precisa de agente e quando uma chamada basta.
- [ ] Desenhar ferramentas por tarefa, não por endpoint.
- [ ] Ler um trace e apontar onde o agente errou.
- [ ] Explicar onde entra aprovação humana.

## Onde isso aparece no trabalho de FDE

Passos do fluxo (estudado no M10) que usam estes temas: [01 · Priorizar o caso de uso](../fluxo/01-priorizar.md), [03 · Desenhar a arquitetura do agente](../fluxo/03-arquitetura-do-agente.md), [04 · Desenhar a plataforma do agente](../fluxo/04-plataforma.md), [06 · Construir o protótipo](../fluxo/06-prototipo.md)

## Minhas notas

_O que aprendi, dúvidas, o que quero aprofundar._
