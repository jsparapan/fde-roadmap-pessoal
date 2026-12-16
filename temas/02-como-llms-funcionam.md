# Step 2 · Como LLMs funcionam

**Por que importa para o FDE:** Para explicar ao cliente por que o modelo alucinou, por que esqueceu algo no meio de um documento longo e por que a resposta demora.

[← Todos os temas](README.md) · [Fluxo de trabalho](../fluxo/README.md)

<a id="generative-ai"></a>
### What is Generative AI? `visto`

[Ler](https://outcomeschool.com/blog/what-is-generative-ai)

IA que produz conteúdo novo. Enquadramento geral para conversas com o negócio.

- **Onde estudar:** [M1 · Como LLMs funcionam](../estudo/M01-como-llms-funcionam.md) (complementar)

<a id="llm"></a>
### How does an LLM work? `visto`

[Ler](https://outcomeschool.com/blog/large-language-model-llm)

Um modelo que prevê o próximo token muito bem. Tudo o mais (agentes, RAG) é construído em volta disso.

- **Onde estudar:** [M1 · Como LLMs funcionam](../estudo/M01-como-llms-funcionam.md) (essencial)
- **Pré-requisitos:** [Neural network](01-ml-essencial.md#neural-network), [Softmax](01-ml-essencial.md#softmax)
- **Desbloqueia:** [Tokenization](02-como-llms-funcionam.md#tokenization), [Hallucination](02-como-llms-funcionam.md#hallucination), [Embeddings](02-como-llms-funcionam.md#embeddings), [Guardrails](09-seguranca-e-confianca.md#guardrails)

<a id="autoregressive"></a>
### What are Autoregressive Models?

[Ler](https://outcomeschool.com/blog/autoregressive-models)

Gera um token por vez, cada um dependendo dos anteriores. Explica streaming e por que respostas longas custam tempo.

- **Onde estudar:** [M1 · Como LLMs funcionam](../estudo/M01-como-llms-funcionam.md) (essencial)
- **Desbloqueia:** [Prefill decode](10-latencia-e-custo.md#prefill-decode)

<a id="pretraining"></a>
### How does Pretraining work?

[Ler](https://outcomeschool.com/blog/llm-pretraining)

Como o modelo aprende o mundo a partir de texto. Explica o corte de conhecimento e por que ele não sabe dos dados do cliente.

- **Onde estudar:** [M1 · Como LLMs funcionam](../estudo/M01-como-llms-funcionam.md) (complementar)

<a id="tokenization"></a>
### Tokenization in LLMs `visto`

[Ler](https://outcomeschool.com/blog/tokenization-in-llms) · [Vídeo](https://www.youtube.com/watch?v=sK2s9I84EVI)

Texto vira pedaços (tokens). Custo, limite de contexto e erros com números dependem disso.

- **Onde estudar:** [M1 · Como LLMs funcionam](../estudo/M01-como-llms-funcionam.md) (essencial)
- **Pré-requisitos:** [LLM](02-como-llms-funcionam.md#llm)
- **Desbloqueia:** [BPE](02-como-llms-funcionam.md#bpe), [Context window](02-como-llms-funcionam.md#context-window)

<a id="bpe"></a>
### What is Byte Pair Encoding (BPE) in LLMs?

[Ler](https://outcomeschool.com/blog/bpe-in-llms)

O algoritmo mais comum de tokenização. Explica por que português gasta mais tokens que inglês.

- **Onde estudar:** [M1 · Como LLMs funcionam](../estudo/M01-como-llms-funcionam.md) (complementar)
- **Pré-requisitos:** [Tokenization](02-como-llms-funcionam.md#tokenization)

<a id="embeddings"></a>
### What are Embeddings? `visto`

[Ler](https://outcomeschool.com/blog/what-are-embeddings) · [Vídeo](https://www.youtube.com/watch?v=LedXW6xl21s)

Significado virando vetor. Pré-requisito direto de busca semântica e RAG.

- **Onde estudar:** [M1 · Como LLMs funcionam](../estudo/M01-como-llms-funcionam.md) (essencial)
- **Pré-requisitos:** [LLM](02-como-llms-funcionam.md#llm)
- **Desbloqueia:** [Cosine similarity](02-como-llms-funcionam.md#cosine), [Embedding model](05-rag.md#embedding-model), [Sparse dense](05-rag.md#sparse-dense)
- **Usado no fluxo:** [06 · Construir o protótipo](../fluxo/06-prototipo.md) (aprofundar)

<a id="cosine"></a>
### How does Cosine Similarity work? `visto`

[Ler](https://outcomeschool.com/blog/cosine-similarity)

Mede o quão parecidos dois vetores são. É a conta por trás da busca vetorial.

- **Onde estudar:** [M1 · Como LLMs funcionam](../estudo/M01-como-llms-funcionam.md) (complementar)
- **Pré-requisitos:** [Embeddings](02-como-llms-funcionam.md#embeddings)
- **Desbloqueia:** [Semantic search](05-rag.md#semantic-search)

<a id="transformer"></a>
### How Does the Transformer Architecture Work?

[Ler](https://outcomeschool.com/blog/decoding-transformer-architecture)

A arquitetura dos LLMs atuais. Saber o desenho geral basta para o FDE.

- **Onde estudar:** [M1 · Como LLMs funcionam](../estudo/M01-como-llms-funcionam.md) (complementar)
- **Pré-requisitos:** [Neural network](01-ml-essencial.md#neural-network)
- **Desbloqueia:** [Self attention](02-como-llms-funcionam.md#self-attention)

<a id="self-attention"></a>
### What is Self Attention in Transformers?

[Ler](https://outcomeschool.com/blog/self-attention-in-transformers)

Cada token olha para os outros para entender contexto. Explica o custo de contextos longos.

- **Onde estudar:** [M1 · Como LLMs funcionam](../estudo/M01-como-llms-funcionam.md) (complementar)
- **Pré-requisitos:** [Transformer](02-como-llms-funcionam.md#transformer)
- **Desbloqueia:** [KV cache](10-latencia-e-custo.md#kv-cache)

<a id="evolucao-arquitetura"></a>
### Evolution of LLM Architecture

[Ler](https://outcomeschool.com/blog/evolution-of-llm-architecture)

Como as arquiteturas mudaram. Contexto histórico; leitura opcional.

- **Onde estudar:** [M1 · Como LLMs funcionam](../estudo/M01-como-llms-funcionam.md) (complementar)

<a id="greedy-beam"></a>
### How do Greedy Decoding and Beam Search differ?

[Ler](https://outcomeschool.com/blog/greedy-decoding-vs-beam-search)

Estratégias para escolher tokens. Ajuda a entender variação entre respostas.

- **Onde estudar:** [M1 · Como LLMs funcionam](../estudo/M01-como-llms-funcionam.md) (complementar)

<a id="temperature"></a>
### How does Temperature control LLM output? `visto`

[Ler](https://outcomeschool.com/blog/how-does-temperature-control-llm-output)

Controla criatividade vs previsibilidade. Para agentes de processo, normalmente baixa.

- **Onde estudar:** [M1 · Como LLMs funcionam](../estudo/M01-como-llms-funcionam.md) (essencial)
- **Pré-requisitos:** [Softmax](01-ml-essencial.md#softmax), [Logits](01-ml-essencial.md#logits)
- **Usado no fluxo:** [06 · Construir o protótipo](../fluxo/06-prototipo.md) (aprofundar)
- **Pratique em:** [Triagem de mensagens de clientes](../projetos/01-triagem-de-mensagens/README.md)

<a id="top-k-top-p"></a>
### How do Top-k and Top-p Sampling work?

[Ler](https://outcomeschool.com/blog/how-do-top-k-and-top-p-sampling-work)

Outros botões de amostragem. Raramente o gargalo, mas cai em entrevista.

- **Onde estudar:** [M1 · Como LLMs funcionam](../estudo/M01-como-llms-funcionam.md) (complementar)

<a id="stop-tokens"></a>
### Stop Tokens in LLMs

[Ler](https://outcomeschool.com/blog/stop-tokens-in-llms)

Como o modelo sabe parar. Útil ao montar saídas estruturadas.

- **Onde estudar:** [M1 · Como LLMs funcionam](../estudo/M01-como-llms-funcionam.md) (complementar)

<a id="logprobs"></a>
### What are Log Probabilities (Logprobs) in LLMs?

[Ler](https://outcomeschool.com/blog/logprobs-in-llms)

A confiança do modelo em cada token. Pode virar sinal de "escalar para humano".

- **Onde estudar:** [M1 · Como LLMs funcionam](../estudo/M01-como-llms-funcionam.md) (complementar)
- **Pré-requisitos:** [Logits](01-ml-essencial.md#logits)
- **Usado no fluxo:** [07 · Criar os evals](../fluxo/07-evals.md) (aprofundar)

<a id="streaming"></a>
### How does Token Streaming work?

[Ler](https://outcomeschool.com/blog/how-does-token-streaming-work)

Mostrar a resposta enquanto é gerada. Muda a percepção de latência do usuário.

- **Onde estudar:** [M1 · Como LLMs funcionam](../estudo/M01-como-llms-funcionam.md) (essencial)
- **Desbloqueia:** [Streaming TTS](13-agente-de-voz.md#streaming-tts)
- **Usado no fluxo:** [06 · Construir o protótipo](../fluxo/06-prototipo.md) (aprofundar)

<a id="context-window"></a>
### How does the Context Window work? `visto`

[Ler](https://outcomeschool.com/blog/context-window) · [Vídeo](https://www.youtube.com/watch?v=CGIhxIaOg3M)

Quanto texto o modelo vê de uma vez. Define se cabe o documento inteiro ou se precisa de RAG.

- **Onde estudar:** [M1 · Como LLMs funcionam](../estudo/M01-como-llms-funcionam.md) (essencial)
- **Pré-requisitos:** [Tokenization](02-como-llms-funcionam.md#tokenization)
- **Desbloqueia:** [Lost in the middle](02-como-llms-funcionam.md#lost-in-the-middle), [Context engineering](04-prompt-e-contexto.md#context-engineering)
- **Usado no fluxo:** [02 · Descobrir o caso de uso](../fluxo/02-descobrir.md) (essencial)

<a id="lost-in-the-middle"></a>
### What is the Lost in the Middle Problem in LLMs?

[Ler](https://outcomeschool.com/blog/lost-in-the-middle-problem-in-llms)

Informação no meio de contextos longos é mais esquecida. Motivo para não "jogar tudo no prompt".

- **Onde estudar:** [M1 · Como LLMs funcionam](../estudo/M01-como-llms-funcionam.md) (essencial)
- **Pré-requisitos:** [Context window](02-como-llms-funcionam.md#context-window)
- **Usado no fluxo:** [08 · Hillclimbing nos evals](../fluxo/08-hillclimbing.md) (essencial)

<a id="hallucination"></a>
### Why Do LLMs Hallucinate? The Token-Level Explanation `visto`

[Ler](https://outcomeschool.com/blog/why-do-llms-hallucinate-the-token-level-explanation)

Por que o modelo inventa com confiança. Você vai explicar isso em toda primeira reunião.

- **Onde estudar:** [M1 · Como LLMs funcionam](../estudo/M01-como-llms-funcionam.md) (essencial)
- **Pré-requisitos:** [LLM](02-como-llms-funcionam.md#llm), [Softmax](01-ml-essencial.md#softmax)
- **Usado no fluxo:** [02 · Descobrir o caso de uso](../fluxo/02-descobrir.md) (essencial), [08 · Hillclimbing nos evals](../fluxo/08-hillclimbing.md) (essencial)
- **Pratique em:** [Assistente de políticas com RAG](../projetos/03-assistente-de-politicas-rag/README.md)
