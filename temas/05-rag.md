# Step 5 · RAG sobre os dados do cliente

**Por que importa para o FDE:** Responder com base nos documentos, tickets e bases do cliente é o que o FDE mais constrói.

[← Todos os temas](README.md) · [Fluxo de trabalho](../fluxo/README.md)

<a id="rag"></a>
### How does RAG work? `visto`

[Ler](https://outcomeschool.com/blog/retrieval-augmented-generation-rag)

Buscar trechos relevantes e entregá-los ao modelo antes da resposta. Resolve "o modelo não conhece nossos dados".

- **Onde estudar:** [M6 · RAG e dados estruturados](../estudo/M06-rag-e-dados.md) (essencial)
- **Pré-requisitos:** [Semantic search](05-rag.md#semantic-search), [Prompt engineering](04-prompt-e-contexto.md#prompt-engineering)
- **Desbloqueia:** [Chunking](05-rag.md#chunking), [HyDE](05-rag.md#hyde), [Query rewriting](05-rag.md#query-rewriting), [Agentic RAG](05-rag.md#agentic-rag), [GraphRAG](05-rag.md#graphrag), [Vectorless RAG](05-rag.md#vectorless-rag), [RAG evaluation](08-avaliacao-e-observabilidade.md#rag-evaluation), [RAG vs fine-tuning](11-fine-tuning.md#rag-vs-ft)
- **Usado no fluxo:** [03 · Desenhar a arquitetura do agente](../fluxo/03-arquitetura-do-agente.md) (essencial), [06 · Construir o protótipo](../fluxo/06-prototipo.md) (essencial)
- **Pratique em:** [Assistente de políticas com RAG](../projetos/03-assistente-de-politicas-rag/README.md)

<a id="embedding-model"></a>
### How does an embedding model work? `visto`

[Ler](https://outcomeschool.com/blog/embedding-model)

O modelo que gera os vetores. Escolher bem (idioma, domínio) muda a qualidade da busca.

- **Onde estudar:** [M6 · RAG e dados estruturados](../estudo/M06-rag-e-dados.md) (essencial)
- **Pré-requisitos:** [Embeddings](02-como-llms-funcionam.md#embeddings)
- **Pratique em:** [Assistente de políticas com RAG](../projetos/03-assistente-de-politicas-rag/README.md)

<a id="vector-db"></a>
### How does a Vector Database work? `visto`

[Ler](https://outcomeschool.com/blog/how-does-a-vector-database-work)

Banco que guarda e busca vetores. Qdrant, pgvector e afins; você viu Qdrant na trilha.

- **Onde estudar:** [M6 · RAG e dados estruturados](../estudo/M06-rag-e-dados.md) (essencial)
- **Pré-requisitos:** [Semantic search](05-rag.md#semantic-search)
- **Desbloqueia:** [ANN](05-rag.md#ann)
- **Pratique em:** [Assistente de políticas com RAG](../projetos/03-assistente-de-politicas-rag/README.md)

<a id="ann"></a>
### How does Approximate Nearest Neighbor (ANN) Search work?

[Ler](https://outcomeschool.com/blog/how-does-approximate-nearest-neighbor-ann-search-work)

Busca aproximada para ser rápida em milhões de vetores. Troca um pouco de precisão por velocidade.

- **Onde estudar:** [M6 · RAG e dados estruturados](../estudo/M06-rag-e-dados.md) (complementar)
- **Pré-requisitos:** [Vector db](05-rag.md#vector-db)
- **Desbloqueia:** [HNSW](05-rag.md#hnsw)

<a id="hnsw"></a>
### How does HNSW work?

[Ler](https://outcomeschool.com/blog/hierarchical-navigable-small-world-hnsw)

O índice ANN mais usado. Útil para ajustar performance de busca.

- **Onde estudar:** [M6 · RAG e dados estruturados](../estudo/M06-rag-e-dados.md) (complementar)
- **Pré-requisitos:** [ANN](05-rag.md#ann)

<a id="semantic-search"></a>
### How does Semantic Search work? `visto`

[Ler](https://outcomeschool.com/blog/how-does-semantic-search-work)

Buscar por significado, não por palavra exata.

- **Onde estudar:** [M6 · RAG e dados estruturados](../estudo/M06-rag-e-dados.md) (essencial)
- **Pré-requisitos:** [Cosine similarity](02-como-llms-funcionam.md#cosine)
- **Desbloqueia:** [Vector db](05-rag.md#vector-db), [Hybrid search](05-rag.md#hybrid-search), [RAG](05-rag.md#rag), [Entender bases de código e legado](15-ai-sdlc.md#sdlc-conhecimento-codigo)

<a id="inverted-index"></a>
### How does an Inverted Index work?

[Ler](https://outcomeschool.com/blog/inverted-index)

Índice de palavras para documentos, a base da busca tradicional. Ainda vence para códigos, nomes e IDs.

- **Onde estudar:** [M6 · RAG e dados estruturados](../estudo/M06-rag-e-dados.md) (complementar)
- **Desbloqueia:** [BM25](05-rag.md#bm25)

<a id="bm25"></a>
### How does BM25 work? `visto`

[Ler](https://outcomeschool.com/blog/bm25)

O ranqueamento clássico por palavra-chave. Metade da busca híbrida.

- **Onde estudar:** [M6 · RAG e dados estruturados](../estudo/M06-rag-e-dados.md) (essencial)
- **Pré-requisitos:** [Inverted index](05-rag.md#inverted-index)
- **Desbloqueia:** [Sparse dense](05-rag.md#sparse-dense)
- **Pratique em:** [Assistente de políticas com RAG](../projetos/03-assistente-de-politicas-rag/README.md)

<a id="sparse-dense"></a>
### How do sparse and dense embeddings differ? `visto`

[Ler](https://outcomeschool.com/blog/sparse-vs-dense-embeddings)

Vetores de palavras vs vetores de significado. Você tem script disso na trilha.

- **Onde estudar:** [M6 · RAG e dados estruturados](../estudo/M06-rag-e-dados.md) (complementar)
- **Pré-requisitos:** [BM25](05-rag.md#bm25), [Embeddings](02-como-llms-funcionam.md#embeddings)
- **Desbloqueia:** [Hybrid search](05-rag.md#hybrid-search)

<a id="hybrid-search"></a>
### How does Hybrid Search work? `visto`

[Ler](https://outcomeschool.com/blog/how-does-hybrid-search-work)

Combinar palavra-chave e semântica. Costuma ser o melhor padrão inicial em dados corporativos.

- **Onde estudar:** [M6 · RAG e dados estruturados](../estudo/M06-rag-e-dados.md) (essencial)
- **Pré-requisitos:** [Sparse dense](05-rag.md#sparse-dense), [Semantic search](05-rag.md#semantic-search)
- **Desbloqueia:** [Reranker](05-rag.md#reranker)
- **Usado no fluxo:** [06 · Construir o protótipo](../fluxo/06-prototipo.md) (essencial)
- **Pratique em:** [Assistente de políticas com RAG](../projetos/03-assistente-de-politicas-rag/README.md)

<a id="reranker"></a>
### How does a Reranker work? `visto`

[Ler](https://outcomeschool.com/blog/how-does-a-reranker-work)

Um segundo modelo reordena os candidatos. Um dos ganhos mais baratos de qualidade.

- **Onde estudar:** [M6 · RAG e dados estruturados](../estudo/M06-rag-e-dados.md) (essencial)
- **Pré-requisitos:** [Hybrid search](05-rag.md#hybrid-search)
- **Desbloqueia:** [ColBERT](05-rag.md#colbert)
- **Usado no fluxo:** [08 · Hillclimbing nos evals](../fluxo/08-hillclimbing.md) (essencial)
- **Pratique em:** [Assistente de políticas com RAG](../projetos/03-assistente-de-politicas-rag/README.md)

<a id="ocr"></a>
### How does OCR with Deep Learning work? `visto`

[Ler](https://outcomeschool.com/blog/optical-character-recognition-ocr)

Extrair texto de imagens e PDFs escaneados. Muito dado de cliente regulado ainda está em papel.

- **Onde estudar:** [M6 · RAG e dados estruturados](../estudo/M06-rag-e-dados.md) (complementar)
- **Usado no fluxo:** [02 · Descobrir o caso de uso](../fluxo/02-descobrir.md) (aprofundar)
- **Pratique em:** [Assistente de políticas com RAG](../projetos/03-assistente-de-politicas-rag/README.md)

<a id="chunking"></a>
### How to Chunk Documents for RAG? `visto`

[Ler](https://outcomeschool.com/blog/chunking-strategies-for-rag)

Como cortar documentos em pedaços. Chunking ruim é a causa mais comum de RAG ruim.

- **Onde estudar:** [M6 · RAG e dados estruturados](../estudo/M06-rag-e-dados.md) (essencial)
- **Pré-requisitos:** [RAG](05-rag.md#rag)
- **Desbloqueia:** [Contextual retrieval](05-rag.md#contextual-retrieval)
- **Usado no fluxo:** [06 · Construir o protótipo](../fluxo/06-prototipo.md) (essencial)
- **Pratique em:** [Assistente de políticas com RAG](../projetos/03-assistente-de-politicas-rag/README.md)

<a id="contextual-retrieval"></a>
### How does Contextual Retrieval work?

[Ler](https://outcomeschool.com/blog/how-does-contextual-retrieval-work)

Acrescentar contexto do documento a cada chunk antes de indexar. Reduz buscas que trazem o trecho errado.

- **Onde estudar:** [M6 · RAG e dados estruturados](../estudo/M06-rag-e-dados.md) (essencial)
- **Pré-requisitos:** [Chunking](05-rag.md#chunking)
- **Usado no fluxo:** [08 · Hillclimbing nos evals](../fluxo/08-hillclimbing.md) (essencial)
- **Pratique em:** [Assistente de políticas com RAG](../projetos/03-assistente-de-politicas-rag/README.md)

<a id="hyde"></a>
### How does HyDE work in RAG?

[Ler](https://outcomeschool.com/blog/how-does-hyde-work)

Gerar uma resposta hipotética e buscar por ela. Ajuda quando a pergunta e o documento usam palavras diferentes.

- **Onde estudar:** [M6 · RAG e dados estruturados](../estudo/M06-rag-e-dados.md) (complementar)
- **Pré-requisitos:** [RAG](05-rag.md#rag)
- **Usado no fluxo:** [08 · Hillclimbing nos evals](../fluxo/08-hillclimbing.md) (aprofundar)

<a id="query-rewriting"></a>
### How do Query Rewriting and Multi-Query Retrieval work?

[Ler](https://outcomeschool.com/blog/how-do-query-rewriting-and-multi-query-retrieval-work)

Reescrever ou multiplicar a pergunta antes de buscar. Bom para perguntas vagas de usuários.

- **Onde estudar:** [M6 · RAG e dados estruturados](../estudo/M06-rag-e-dados.md) (complementar)
- **Pré-requisitos:** [RAG](05-rag.md#rag)
- **Usado no fluxo:** [08 · Hillclimbing nos evals](../fluxo/08-hillclimbing.md) (aprofundar)
- **Pratique em:** [Assistente de políticas com RAG](../projetos/03-assistente-de-politicas-rag/README.md)

<a id="colbert"></a>
### What is ColBERT? Late Interaction Retrieval Explained

[Ler](https://outcomeschool.com/blog/decoding-colbert)

Busca que compara token a token. Mais precisa e mais cara; para quando o híbrido não basta.

- **Onde estudar:** [M6 · RAG e dados estruturados](../estudo/M06-rag-e-dados.md) (complementar)
- **Pré-requisitos:** [Reranker](05-rag.md#reranker)
- **Usado no fluxo:** [08 · Hillclimbing nos evals](../fluxo/08-hillclimbing.md) (aprofundar)

<a id="image-embeddings"></a>
### How do Image Embeddings work?

[Ler](https://outcomeschool.com/blog/how-do-image-embeddings-work)

Vetores para imagens. Para catálogos de produto e documentos visuais.

- **Onde estudar:** [M6 · RAG e dados estruturados](../estudo/M06-rag-e-dados.md) (complementar)

<a id="embedding-cache"></a>
### How does an Embedding Cache work?

[Ler](https://outcomeschool.com/blog/how-does-an-embedding-cache-work)

Não recalcular vetores já calculados. Economia simples na ingestão.

- **Onde estudar:** [M6 · RAG e dados estruturados](../estudo/M06-rag-e-dados.md) (complementar)

<a id="semantic-cache"></a>
### How does Semantic Caching work?

[Ler](https://outcomeschool.com/blog/how-does-semantic-caching-work)

Reaproveitar respostas para perguntas parecidas. Corta custo, mas exige cuidado com dados que mudam.

- **Onde estudar:** [M6 · RAG e dados estruturados](../estudo/M06-rag-e-dados.md) (complementar)
- **Usado no fluxo:** [09 · Montar o ambiente de produção](../fluxo/09-ambiente-de-producao.md) (aprofundar), [12 · Planejar o rollout](../fluxo/12-rollout.md) (aprofundar)
- **Pratique em:** [Produção e operação da plataforma Aurora](../projetos/05-producao-e-operacao/README.md)

<a id="agentic-rag"></a>
### What is Agentic RAG? `visto`

[Ler](https://outcomeschool.com/blog/agentic-rag) · [Vídeo](https://www.youtube.com/watch?v=6nSegpuWJVw)

O agente decide quando, onde e quantas vezes buscar. Passo natural quando um RAG fixo não dá conta.

- **Onde estudar:** [M6 · RAG e dados estruturados](../estudo/M06-rag-e-dados.md) (complementar)
- **Pré-requisitos:** [RAG](05-rag.md#rag), [Agent loop](06-agentes-e-ferramentas.md#agent-loop)
- **Usado no fluxo:** [03 · Desenhar a arquitetura do agente](../fluxo/03-arquitetura-do-agente.md) (essencial)

<a id="graphrag"></a>
### What is GraphRAG? `visto`

[Ler](https://outcomeschool.com/blog/graphrag)

Usar um grafo de conhecimento para perguntas sobre relações. Caro de montar; use quando relações importam.

- **Onde estudar:** [M6 · RAG e dados estruturados](../estudo/M06-rag-e-dados.md) (complementar)
- **Pré-requisitos:** [RAG](05-rag.md#rag)

<a id="vectorless-rag"></a>
### What is Vectorless RAG?

[Ler](https://outcomeschool.com/blog/vectorless-rag)

RAG sem banco vetorial (navegação, busca por palavra, ferramentas). Às vezes é a solução mais simples.

- **Onde estudar:** [M6 · RAG e dados estruturados](../estudo/M06-rag-e-dados.md) (complementar)
- **Pré-requisitos:** [RAG](05-rag.md#rag)

<a id="text-to-sql"></a>
### How does Text-to-SQL work with LLMs?

[Ler](https://outcomeschool.com/blog/text-to-sql)

Pergunta em linguagem natural vira SQL. Seu ponto forte como analytics engineer: dados estruturados são outro tipo de RAG.

- **Onde estudar:** [M6 · RAG e dados estruturados](../estudo/M06-rag-e-dados.md) (essencial)
- **Pré-requisitos:** [Prompt engineering](04-prompt-e-contexto.md#prompt-engineering), [Constrained decoding](06-agentes-e-ferramentas.md#constrained-decoding)
- **Usado no fluxo:** [02 · Descobrir o caso de uso](../fluxo/02-descobrir.md) (aprofundar)
- **Pratique em:** [Analista de dados conversacional (text-to-SQL + MCP)](../projetos/02-analista-de-dados-conversacional/README.md)
