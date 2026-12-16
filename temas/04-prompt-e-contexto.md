# Step 4 · Prompt engineering e context engineering

**Por que importa para o FDE:** É o jeito mais rápido e barato de melhorar resultados. Em quase todo projeto, a primeira grande vitória vem daqui.

[← Todos os temas](README.md) · [Fluxo de trabalho](../fluxo/README.md)

<a id="prompt-engineering"></a>
### How does Prompt Engineering work? `visto`

[Ler](https://outcomeschool.com/blog/prompt-engineering)

Escrever instruções que o modelo segue bem. Num agente, o SOP do cliente vira o núcleo do prompt.

- **Onde estudar:** [M2 · Prompt e contexto](../estudo/M02-prompt-e-contexto.md) (essencial)
- **Desbloqueia:** [Context engineering](04-prompt-e-contexto.md#context-engineering), [RAG](05-rag.md#rag), [Text-to-SQL](05-rag.md#text-to-sql), [System prompt](04-prompt-e-contexto.md#system-prompt), [In context learning](04-prompt-e-contexto.md#in-context-learning), [Chain-of-thought](04-prompt-e-contexto.md#cot), [Prompt chaining](04-prompt-e-contexto.md#prompt-chaining), [Function calling](06-agentes-e-ferramentas.md#function-calling)
- **Usado no fluxo:** [06 · Construir o protótipo](../fluxo/06-prototipo.md) (essencial)
- **Pratique em:** [Triagem de mensagens de clientes](../projetos/01-triagem-de-mensagens/README.md)

<a id="system-prompt"></a>
### How does the System Prompt work? `visto`

[Ler](https://outcomeschool.com/blog/system-prompt)

A instrução fixa que define papel, regras e formato. É a primeira peça que você ajusta no hillclimbing.

- **Onde estudar:** [M2 · Prompt e contexto](../estudo/M02-prompt-e-contexto.md) (essencial)
- **Pré-requisitos:** [Prompt engineering](04-prompt-e-contexto.md#prompt-engineering)
- **Usado no fluxo:** [06 · Construir o protótipo](../fluxo/06-prototipo.md) (essencial), [08 · Hillclimbing nos evals](../fluxo/08-hillclimbing.md) (essencial)
- **Pratique em:** [Triagem de mensagens de clientes](../projetos/01-triagem-de-mensagens/README.md)

<a id="in-context-learning"></a>
### How does In-Context Learning work?

[Ler](https://outcomeschool.com/blog/in-context-learning)

Ensinar com exemplos dentro do prompt. Casos difíceis do golden dataset viram exemplos.

- **Onde estudar:** [M2 · Prompt e contexto](../estudo/M02-prompt-e-contexto.md) (essencial)
- **Pré-requisitos:** [Prompt engineering](04-prompt-e-contexto.md#prompt-engineering)
- **Usado no fluxo:** [06 · Construir o protótipo](../fluxo/06-prototipo.md) (essencial)
- **Pratique em:** [Triagem de mensagens de clientes](../projetos/01-triagem-de-mensagens/README.md)

<a id="cot"></a>
### How does Chain-of-Thought (CoT) Prompting work?

[Ler](https://outcomeschool.com/blog/how-does-chain-of-thought-prompting-work)

Pedir o raciocínio passo a passo. Melhora julgamento e deixa o trace auditável.

- **Onde estudar:** [M2 · Prompt e contexto](../estudo/M02-prompt-e-contexto.md) (essencial)
- **Pré-requisitos:** [Prompt engineering](04-prompt-e-contexto.md#prompt-engineering)
- **Desbloqueia:** [Self consistency](04-prompt-e-contexto.md#self-consistency), [Tree of thoughts](04-prompt-e-contexto.md#tree-of-thoughts)
- **Usado no fluxo:** [06 · Construir o protótipo](../fluxo/06-prototipo.md) (aprofundar)

<a id="self-consistency"></a>
### How does Self-Consistency Prompting work?

[Ler](https://outcomeschool.com/blog/self-consistency-prompting)

Gerar várias respostas e ficar com a mais frequente. Troca custo por confiabilidade.

- **Onde estudar:** [M2 · Prompt e contexto](../estudo/M02-prompt-e-contexto.md) (complementar)
- **Pré-requisitos:** [Chain-of-thought](04-prompt-e-contexto.md#cot)
- **Usado no fluxo:** [08 · Hillclimbing nos evals](../fluxo/08-hillclimbing.md) (aprofundar)

<a id="prompt-chaining"></a>
### How does Prompt Chaining work?

[Ler](https://outcomeschool.com/blog/how-does-prompt-chaining-work)

Quebrar a tarefa em chamadas encadeadas. Muitas vezes resolve sem precisar de um agente.

- **Onde estudar:** [M2 · Prompt e contexto](../estudo/M02-prompt-e-contexto.md) (essencial)
- **Pré-requisitos:** [Prompt engineering](04-prompt-e-contexto.md#prompt-engineering)
- **Usado no fluxo:** [01 · Priorizar o caso de uso](../fluxo/01-priorizar.md) (essencial), [03 · Desenhar a arquitetura do agente](../fluxo/03-arquitetura-do-agente.md) (essencial)

<a id="tree-of-thoughts"></a>
### How does Tree of Thoughts work?

[Ler](https://outcomeschool.com/blog/how-does-tree-of-thoughts-work)

Explorar vários caminhos de raciocínio. Técnica de nicho; saiba que existe.

- **Onde estudar:** [M2 · Prompt e contexto](../estudo/M02-prompt-e-contexto.md) (complementar)
- **Pré-requisitos:** [Chain-of-thought](04-prompt-e-contexto.md#cot)

<a id="context-engineering"></a>
### What is Context Engineering? `visto`

[Ler](https://outcomeschool.com/blog/context-engineering)

Decidir o que entra no contexto, quando e em que ordem. É o trabalho central de quem constrói agentes.

- **Onde estudar:** [M2 · Prompt e contexto](../estudo/M02-prompt-e-contexto.md) (essencial)
- **Pré-requisitos:** [Context window](02-como-llms-funcionam.md#context-window), [Prompt engineering](04-prompt-e-contexto.md#prompt-engineering)
- **Desbloqueia:** [Context compaction](04-prompt-e-contexto.md#context-compaction), [Contexto para agentes de código](15-ai-sdlc.md#sdlc-contexto)
- **Usado no fluxo:** [06 · Construir o protótipo](../fluxo/06-prototipo.md) (essencial)
- **Pratique em:** [Analista de dados conversacional (text-to-SQL + MCP)](../projetos/02-analista-de-dados-conversacional/README.md)

<a id="context-compaction"></a>
### How does Context Compaction work?

[Ler](https://outcomeschool.com/blog/how-does-context-compaction-work)

Resumir o histórico para caber no contexto. Necessário em agentes de tarefas longas.

- **Onde estudar:** [M2 · Prompt e contexto](../estudo/M02-prompt-e-contexto.md) (complementar)
- **Pré-requisitos:** [Context engineering](04-prompt-e-contexto.md#context-engineering)
- **Usado no fluxo:** [08 · Hillclimbing nos evals](../fluxo/08-hillclimbing.md) (aprofundar)

<a id="prompt-caching"></a>
### How does Prompt Caching work?

[Ler](https://outcomeschool.com/blog/how-does-prompt-caching-work)

Reaproveitar a parte fixa do prompt entre chamadas. Corta custo e latência com quase nenhum esforço.

- **Onde estudar:** [M2 · Prompt e contexto](../estudo/M02-prompt-e-contexto.md) (essencial)
- **Pré-requisitos:** [KV cache](10-latencia-e-custo.md#kv-cache)
- **Desbloqueia:** [Custo e tokens de agentes de código](15-ai-sdlc.md#sdlc-custo)
- **Usado no fluxo:** [09 · Montar o ambiente de produção](../fluxo/09-ambiente-de-producao.md) (essencial)
- **Pratique em:** [Produção e operação da plataforma Aurora](../projetos/05-producao-e-operacao/README.md)
