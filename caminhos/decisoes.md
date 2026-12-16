# Caminhos: decisões no projeto

Árvores de decisão para as perguntas que aparecem durante um projeto real. Cada uma indica em que passo do fluxo ela costuma surgir e quais temas sustentam a decisão.

- [Isso precisa mesmo de um agente?](#d-agente) (passo 01)
- [Como o modelo vai saber o que o cliente sabe?](#d-conhecimento) (passo 02)
- [Qual estratégia de busca usar no RAG?](#d-retrieval) (passo 06)
- [Qual modelo usar?](#d-modelo) (passo 06)
- [Workflow, agente único ou subagentes?](#d-arquitetura) (passo 03)
- [O sistema do cliente não tem API boa. E agora?](#d-legado) (passo 04)
- [Onde o agente roda?](#d-hospedagem) (passo 04)
- [O eval não sobe. Onde mexer?](#d-eval-falhando) (passo 08)
- [Está lento ou caro demais. O que fazer?](#d-latencia) (passo 10)
- [Como ligar o agente em produção?](#d-rollout) (passo 12)
- [Agente de voz: cascata ou fala-para-fala?](#d-voz) (passo 03)

<a id="d-agente"></a>
## Isso precisa mesmo de um agente?

Aparece em: [01 · Priorizar o caso de uso](../fluxo/01-priorizar.md)

```mermaid
flowchart TD
  A["Ideia de caso de uso"] --> B(["Um produto pronto resolve?"]):::q
  B -- sim --> R1["Redirecionar: use o produto"]
  B -- não --> C(["É previsão sobre dados históricos?"]):::q
  C -- sim --> R2["Redirecionar: modelo de ML"]
  C -- não --> D(["É otimização com regras claras?"]):::q
  D -- sim --> R3["Redirecionar: solver ou código"]
  D -- não --> E(["Uma chamada de API resolve? classificar, resumir, extrair"]):::q
  E -- sim --> R4["Uma chamada + código em volta"]
  E -- não --> F(["Vários passos, julgamento, SOP, saída verificável, gatilho e pronto definidos?"]):::q
  F -- não --> R5["Backlog ou redesenhar o escopo"]
  F -- sim --> G(["Valor, volume, erro tolerável e controles compensatórios?"]):::q
  G -- não --> R5
  G -- sim --> H(["Prontidão: sistemas, dados, pessoas, compliance"]):::q
  H -- falta algo --> R6["Adiar com data"]
  H -- tudo ok --> OK["Construir"]
  classDef q fill:#fff1e6,stroke:#ff7a1a,color:#10223a
```

Avalie o processo passo a passo: passos determinísticos viram código mesmo dentro de um projeto de agente. Muitos pedidos de "agente" terminam como uma chamada bem feita mais código, e isso é um bom resultado.

Temas: [LLM vs agent](../temas/06-agentes-e-ferramentas.md#llm-vs-agent), [Agent vs chatbot](../temas/06-agentes-e-ferramentas.md#agent-vs-chatbot), [Prompt chaining](../temas/04-prompt-e-contexto.md#prompt-chaining), [Machine learning](../temas/01-ml-essencial.md#machine-learning), [Supervisionado](../temas/01-ml-essencial.md#supervisionado)

<a id="d-conhecimento"></a>
## Como o modelo vai saber o que o cliente sabe?

Aparece em: [02 · Descobrir o caso de uso](../fluxo/02-descobrir.md)

```mermaid
flowchart TD
  A["O modelo precisa de conhecimento do cliente"] --> B(["Cabe no contexto e muda pouco?"]):::q
  B -- sim --> P["Colocar no prompt + prompt caching"]
  B -- não --> C(["Os dados são tabelas e métricas?"]):::q
  C -- sim --> S["Text-to-SQL ou ferramentas sobre a camada semântica"]
  C -- não --> D(["São documentos e textos?"]):::q
  D -- sim --> R["RAG"]
  D -- não --> E(["O problema é comportamento, estilo ou formato, não conhecimento?"]):::q
  E -- sim --> F["Fine-tuning, depois de esgotar prompt e exemplos"]
  E -- não --> G["Ferramentas que consultam o sistema na hora"]
  classDef q fill:#fff1e6,stroke:#ff7a1a,color:#10223a
```

Regra prática: RAG e ferramentas para conhecimento que muda; fine-tuning para comportamento estável. Dados estruturados quase sempre ficam melhores atrás de ferramentas ou SQL do que vetorizados.

Temas: [Context window](../temas/02-como-llms-funcionam.md#context-window), [Prompt caching](../temas/04-prompt-e-contexto.md#prompt-caching), [Text-to-SQL](../temas/05-rag.md#text-to-sql), [RAG](../temas/05-rag.md#rag), [RAG vs fine-tuning](../temas/11-fine-tuning.md#rag-vs-ft), [Fine tuning](../temas/11-fine-tuning.md#fine-tuning), [Function calling](../temas/06-agentes-e-ferramentas.md#function-calling)

<a id="d-retrieval"></a>
## Qual estratégia de busca usar no RAG?

Aparece em: [06 · Construir o protótipo](../fluxo/06-prototipo.md)

```mermaid
flowchart TD
  A["Começar"] --> B["Busca híbrida: BM25 + vetores"]
  B --> C(["Os trechos certos aparecem no top 20?"]):::q
  C -- não --> D(["Problema é o corte dos documentos?"]):::q
  D -- sim --> E["Rever chunking + contextual retrieval"]
  D -- não --> F(["Perguntas vagas ou com outras palavras?"]):::q
  F -- sim --> G["Query rewriting ou HyDE"]
  F -- não --> H["Trocar ou ajustar o modelo de embedding"]
  C -- sim --> I(["Aparecem, mas fora do top 5?"]):::q
  I -- sim --> J["Adicionar reranker"]
  I -- não --> K(["Pergunta exige relações entre entidades?"]):::q
  K -- sim --> L["GraphRAG"]
  K -- não --> M(["Exige várias buscas encadeadas?"]):::q
  M -- sim --> N["Agentic RAG"]
  M -- não --> O["Pronto: medir com RAG eval"]
  classDef q fill:#fff1e6,stroke:#ff7a1a,color:#10223a
```

Meça a busca separada da resposta. A maior parte dos problemas de RAG está no chunking e na busca, não no modelo.

Temas: [Hybrid search](../temas/05-rag.md#hybrid-search), [BM25](../temas/05-rag.md#bm25), [Chunking](../temas/05-rag.md#chunking), [Contextual retrieval](../temas/05-rag.md#contextual-retrieval), [Query rewriting](../temas/05-rag.md#query-rewriting), [HyDE](../temas/05-rag.md#hyde), [Embedding model](../temas/05-rag.md#embedding-model), [Reranker](../temas/05-rag.md#reranker), [GraphRAG](../temas/05-rag.md#graphrag), [Agentic RAG](../temas/05-rag.md#agentic-rag), [RAG evaluation](../temas/08-avaliacao-e-observabilidade.md#rag-evaluation)

<a id="d-modelo"></a>
## Qual modelo usar?

Aparece em: [06 · Construir o protótipo](../fluxo/06-prototipo.md)

```mermaid
flowchart TD
  A["Tarefa"] --> B(["Os dados podem sair do ambiente do cliente?"]):::q
  B -- não --> C["Modelo aberto self-hosted ou hospedagem no ambiente do cliente"]
  B -- sim --> D(["Tarefa de julgamento com vários passos?"]):::q
  D -- sim --> E["Modelo forte ou de raciocínio"]
  D -- não --> F(["Classificação ou roteamento de alto volume?"]):::q
  F -- sim --> G["Modelo pequeno, depois considerar destilação"]
  F -- não --> H["Modelo intermediário"]
  E --> I(["Custo ou latência estouram?"]):::q
  I -- sim --> J["Roteamento: pequeno para casos fáceis, forte para difíceis"]
  classDef q fill:#fff1e6,stroke:#ff7a1a,color:#10223a
```

Comece com o modelo mais capaz para provar que a tarefa é possível, meça com o eval e só então desça para modelos mais baratos onde a nota se mantém.

Temas: [SLM](../temas/03-escolha-de-modelo.md#slm), [LRM](../temas/03-escolha-de-modelo.md#lrm), [Test time compute](../temas/03-escolha-de-modelo.md#test-time-compute), [LLM routing](../temas/03-escolha-de-modelo.md#llm-routing), [Distillation](../temas/11-fine-tuning.md#distillation), [MoE](../temas/03-escolha-de-modelo.md#moe), [vLLM](../temas/10-latencia-e-custo.md#vllm)

<a id="d-arquitetura"></a>
## Workflow, agente único ou subagentes?

Aparece em: [03 · Desenhar a arquitetura do agente](../fluxo/03-arquitetura-do-agente.md)

```mermaid
flowchart TD
  A["Processo redesenhado"] --> B(["A ordem dos passos é sempre a mesma?"]):::q
  B -- sim --> C["Workflow: prompt chaining ou grafo"]
  B -- não --> D(["Um agente com boas ferramentas dá conta do contexto?"]):::q
  D -- sim --> E["Agente único: loop ReAct"]
  D -- não --> F(["Partes independentes que poluem o contexto?"]):::q
  F -- sim --> G["Agente principal + subagentes"]
  F -- não --> H["Plan-and-execute"]
  C --> X(["Ação irreversível ou de alto risco?"]):::q
  E --> X
  G --> X
  H --> X
  X -- sim --> Y["Checkpoint humano antes da ação"]
  classDef q fill:#fff1e6,stroke:#ff7a1a,color:#10223a
```

Prefira o desenho mais simples que passa no eval. Multiagente aumenta custo e dificulta a leitura de traces.

Temas: [Prompt chaining](../temas/04-prompt-e-contexto.md#prompt-chaining), [Graph engineering](../temas/07-engenharia-agentica.md#graph-engineering), [ReAct](../temas/06-agentes-e-ferramentas.md#react), [Plan execute](../temas/06-agentes-e-ferramentas.md#plan-execute), [Subagents](../temas/06-agentes-e-ferramentas.md#subagents), [Multi agent](../temas/06-agentes-e-ferramentas.md#multi-agent), [Human-in-the-loop](../temas/06-agentes-e-ferramentas.md#hitl)

<a id="d-legado"></a>
## O sistema do cliente não tem API boa. E agora?

Aparece em: [04 · Desenhar a plataforma do agente](../fluxo/04-plataforma.md)

```mermaid
flowchart TD
  A["Sistema do cliente"] --> B(["Tem API?"]):::q
  B -- sim --> C["Servidor MCP com ferramentas por tarefa"]
  B -- não --> D(["Tem banco acessível?"]):::q
  D -- sim --> E["MCP somente leitura sobre o banco + escrita por fila ou API nova"]
  D -- não --> F(["É web?"]):::q
  F -- sim --> G["Browser agent, com cuidado"]
  F -- não --> H["Computer-use agent ou exportação em lote"]
  classDef q fill:#fff1e6,stroke:#ff7a1a,color:#10223a
```

Ferramentas devem refletir a tarefa do agente (ex.: buscar_pedido_com_entrega), não a lista de endpoints. Isso reduz chamadas e erros.

Temas: [MCP](../temas/06-agentes-e-ferramentas.md#mcp), [MCP vs API](../temas/06-agentes-e-ferramentas.md#mcp-vs-api), [Browser agents](../temas/06-agentes-e-ferramentas.md#browser-agents), [Computer use](../temas/06-agentes-e-ferramentas.md#computer-use), [Agent security](../temas/09-seguranca-e-confianca.md#agent-security)

<a id="d-hospedagem"></a>
## Onde o agente roda?

Aparece em: [04 · Desenhar a plataforma do agente](../fluxo/04-plataforma.md)

```mermaid
flowchart TD
  A["Restrições"] --> B(["Dados podem ir para fornecedor externo?"]):::q
  B -- sim --> C(["Time do cliente quer operar infra?"]):::q
  C -- não --> D["Hospedado pela Anthropic: Claude Managed Agents"]
  C -- sim --> E["Provedor terceiro ou nuvem do cliente"]
  B -- não --> F["Self-hosted / on premises"]
  classDef q fill:#fff1e6,stroke:#ff7a1a,color:#10223a
```

Decida pelas restrições: para onde os dados podem ir, o que o time de plataforma sabe operar e quem mantém depois da entrega.

Temas: [Cloud vs device](../temas/12-system-design-e-infra.md#cloud-vs-device), [Model serving](../temas/12-system-design-e-infra.md#model-serving), [LLM gateway](../temas/12-system-design-e-infra.md#llm-gateway), [vLLM](../temas/10-latencia-e-custo.md#vllm)

<a id="d-eval-falhando"></a>
## O eval não sobe. Onde mexer?

Aparece em: [08 · Hillclimbing nos evals](../fluxo/08-hillclimbing.md)

```mermaid
flowchart TD
  A["Falhas agrupadas por modo"] --> B(["O gabarito está certo?"]):::q
  B -- não --> C["Corrigir o rótulo com o SME e registrar"]
  B -- sim --> D(["O agente teve a informação certa?"]):::q
  D -- não --> E(["Faltou buscar?"]):::q
  E -- sim --> F["Melhorar ferramentas ou retrieval"]
  E -- não --> G["Contexto longo demais: compactar ou reordenar"]
  D -- sim --> H(["Usou a ferramenta errada ou na ordem errada?"]):::q
  H -- sim --> I["Descrições de ferramentas e exemplos"]
  H -- não --> J(["Raciocinou errado sobre a regra?"]):::q
  J -- sim --> K["System prompt, skills, exemplos difíceis"]
  J -- não --> L["Formato de saída: schema e constrained decoding"]
  K --> M(["Depois de vários ciclos ainda falha?"]):::q
  M -- sim --> N["Modelo mais forte, depois considerar fine-tuning"]
  classDef q fill:#fff1e6,stroke:#ff7a1a,color:#10223a
```

Corrija o modo de falha mais comum, não o caso mais recente, e sempre rode o conjunto inteiro depois para pegar regressões.

Temas: [Observability](../temas/08-avaliacao-e-observabilidade.md#observability), [Lost in the middle](../temas/02-como-llms-funcionam.md#lost-in-the-middle), [Context compaction](../temas/04-prompt-e-contexto.md#context-compaction), [System prompt](../temas/04-prompt-e-contexto.md#system-prompt), [In context learning](../temas/04-prompt-e-contexto.md#in-context-learning), [Constrained decoding](../temas/06-agentes-e-ferramentas.md#constrained-decoding), [Reranker](../temas/05-rag.md#reranker), [Fine tuning](../temas/11-fine-tuning.md#fine-tuning)

<a id="d-latencia"></a>
## Está lento ou caro demais. O que fazer?

Aparece em: [10 · Rodar em modo sombra](../fluxo/10-modo-sombra.md)

```mermaid
flowchart TD
  A["Medir nos traces"] --> B(["O tempo até o primeiro token é o problema?"]):::q
  B -- sim --> C["Prompt caching, prompt menor, streaming"]
  B -- não --> D(["Muitas chamadas por caso?"]):::q
  D -- sim --> E["Ferramentas por tarefa, menos voltas no loop"]
  D -- não --> F(["Modelo maior que o necessário?"]):::q
  F -- sim --> G["Roteamento ou destilação"]
  F -- não --> H(["Perguntas repetidas?"]):::q
  H -- sim --> I["Semantic cache"]
  H -- não --> J(["Self-hosted?"]):::q
  J -- sim --> K["vLLM, quantização, batching, speculative decoding"]
  classDef q fill:#fff1e6,stroke:#ff7a1a,color:#10223a
```

Primeiro meça custo e latência por caso; quase sempre o ganho maior está em menos chamadas e prompts menores, antes de mexer em infra.

Temas: [Prefill decode](../temas/10-latencia-e-custo.md#prefill-decode), [Prompt caching](../temas/04-prompt-e-contexto.md#prompt-caching), [Streaming](../temas/02-como-llms-funcionam.md#streaming), [LLM routing](../temas/03-escolha-de-modelo.md#llm-routing), [Distillation](../temas/11-fine-tuning.md#distillation), [Semantic cache](../temas/05-rag.md#semantic-cache), [vLLM](../temas/10-latencia-e-custo.md#vllm), [Quantization](../temas/10-latencia-e-custo.md#quantization), [Continuous batching](../temas/10-latencia-e-custo.md#continuous-batching), [Speculative decoding](../temas/10-latencia-e-custo.md#speculative-decoding)

<a id="d-rollout"></a>
## Como ligar o agente em produção?

Aparece em: [12 · Planejar o rollout](../fluxo/12-rollout.md)

```mermaid
flowchart TD
  A["Resultados do modo sombra"] --> B(["Desempenho uniforme entre tipos de caso?"]):::q
  B -- sim --> C(["Risco baixo e rollback fácil?"]):::q
  C -- sim --> D["Tudo de uma vez"]
  C -- não --> E["Piloto com prazo"]
  B -- não --> F["Por tipo de caso, começando pelos melhores"]
  D --> G["Revisão humana inicial, reduzida com evidência"]
  E --> G
  F --> G
  classDef q fill:#fff1e6,stroke:#ff7a1a,color:#10223a
```

Defina antes um gatilho de rollback objetivo que o plantão aciona sem reunião.

Temas: [Human-in-the-loop](../temas/06-agentes-e-ferramentas.md#hitl), [Guardrails](../temas/09-seguranca-e-confianca.md#guardrails), [Shadow deployment](../temas/12-system-design-e-infra.md#shadow-deployment)

<a id="d-voz"></a>
## Agente de voz: cascata ou fala-para-fala?

Aparece em: [03 · Desenhar a arquitetura do agente](../fluxo/03-arquitetura-do-agente.md)

```mermaid
flowchart TD
  A["Caso de voz"] --> B(["Precisa de muitas ferramentas e controle fino do texto?"]):::q
  B -- sim --> C["Cascata: ASR -> LLM -> TTS"]
  B -- não --> D(["Naturalidade e latência mínima são prioridade?"]):::q
  D -- sim --> E["Speech-to-speech"]
  D -- não --> C
  C --> F["Orçamento de latência por etapa"]
  E --> F
  classDef q fill:#fff1e6,stroke:#ff7a1a,color:#10223a
```

Em ambos os casos, comece pelo orçamento de latência e pelo tempo até o primeiro áudio.

Temas: [Cascata vs S2S](../temas/13-agente-de-voz.md#cascaded-vs-s2s), [Latency budget](../temas/13-agente-de-voz.md#latency-budget), [Time to first audio](../temas/13-agente-de-voz.md#ttfa), [Voice function calling](../temas/13-agente-de-voz.md#voice-function-calling)
