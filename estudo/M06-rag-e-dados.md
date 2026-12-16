# M6 · RAG e dados estruturados

**Duração:** 2 semanas

[← M5](M05-agentes-e-ferramentas.md) · [Plano](README.md) · [M7 →](M07-seguranca-e-confianca.md)

> Fazer o modelo responder com base nos documentos e nas bases do cliente, medindo a busca separada da resposta. Inclui text-to-SQL, onde sua experiência de analytics conta muito.

## Temas essenciais

- [ ] [RAG](../temas/05-rag.md#rag) `visto`: Buscar trechos relevantes e entregá-los ao modelo antes da resposta. Resolve "o modelo não conhece nossos dados". · [ler](https://outcomeschool.com/blog/retrieval-augmented-generation-rag)
- [ ] [Embedding model](../temas/05-rag.md#embedding-model) `visto`: O modelo que gera os vetores. Escolher bem (idioma, domínio) muda a qualidade da busca. · [ler](https://outcomeschool.com/blog/embedding-model)
- [ ] [Vector db](../temas/05-rag.md#vector-db) `visto`: Banco que guarda e busca vetores. Qdrant, pgvector e afins; você viu Qdrant na trilha. · [ler](https://outcomeschool.com/blog/how-does-a-vector-database-work)
- [ ] [Semantic search](../temas/05-rag.md#semantic-search) `visto`: Buscar por significado, não por palavra exata. · [ler](https://outcomeschool.com/blog/how-does-semantic-search-work)
- [ ] [BM25](../temas/05-rag.md#bm25) `visto`: O ranqueamento clássico por palavra-chave. Metade da busca híbrida. · [ler](https://outcomeschool.com/blog/bm25)
- [ ] [Hybrid search](../temas/05-rag.md#hybrid-search) `visto`: Combinar palavra-chave e semântica. Costuma ser o melhor padrão inicial em dados corporativos. · [ler](https://outcomeschool.com/blog/how-does-hybrid-search-work)
- [ ] [Reranker](../temas/05-rag.md#reranker) `visto`: Um segundo modelo reordena os candidatos. Um dos ganhos mais baratos de qualidade. · [ler](https://outcomeschool.com/blog/how-does-a-reranker-work)
- [ ] [Chunking](../temas/05-rag.md#chunking) `visto`: Como cortar documentos em pedaços. Chunking ruim é a causa mais comum de RAG ruim. · [ler](https://outcomeschool.com/blog/chunking-strategies-for-rag)
- [ ] [Contextual retrieval](../temas/05-rag.md#contextual-retrieval): Acrescentar contexto do documento a cada chunk antes de indexar. Reduz buscas que trazem o trecho errado. · [ler](https://outcomeschool.com/blog/how-does-contextual-retrieval-work)
- [ ] [RAG evaluation](../temas/08-avaliacao-e-observabilidade.md#rag-evaluation) `visto`: Avaliar busca e resposta separadamente. Você viu RAGAS na trilha. · [ler](https://outcomeschool.com/blog/rag-evaluation)
- [ ] [Text-to-SQL](../temas/05-rag.md#text-to-sql): Pergunta em linguagem natural vira SQL. Seu ponto forte como analytics engineer: dados estruturados são outro tipo de RAG. · [ler](https://outcomeschool.com/blog/text-to-sql)
- [ ] [RAG vs fine-tuning](../temas/11-fine-tuning.md#rag-vs-ft) `visto`: RAG para conhecimento que muda; fine-tuning para comportamento estável. Pergunta clássica da primeira reunião. · [ler](https://outcomeschool.com/blog/rag-vs-fine-tuning)

## Complementares (quando sobrar tempo ou o assunto pedir)

- [ ] [ANN](../temas/05-rag.md#ann): Busca aproximada para ser rápida em milhões de vetores. Troca um pouco de precisão por velocidade. · [ler](https://outcomeschool.com/blog/how-does-approximate-nearest-neighbor-ann-search-work)
- [ ] [HNSW](../temas/05-rag.md#hnsw): O índice ANN mais usado. Útil para ajustar performance de busca. · [ler](https://outcomeschool.com/blog/hierarchical-navigable-small-world-hnsw)
- [ ] [Inverted index](../temas/05-rag.md#inverted-index): Índice de palavras para documentos, a base da busca tradicional. Ainda vence para códigos, nomes e IDs. · [ler](https://outcomeschool.com/blog/inverted-index)
- [ ] [Sparse dense](../temas/05-rag.md#sparse-dense) `visto`: Vetores de palavras vs vetores de significado. Você tem script disso na trilha. · [ler](https://outcomeschool.com/blog/sparse-vs-dense-embeddings)
- [ ] [OCR](../temas/05-rag.md#ocr) `visto`: Extrair texto de imagens e PDFs escaneados. Muito dado de cliente regulado ainda está em papel. · [ler](https://outcomeschool.com/blog/optical-character-recognition-ocr)
- [ ] [HyDE](../temas/05-rag.md#hyde): Gerar uma resposta hipotética e buscar por ela. Ajuda quando a pergunta e o documento usam palavras diferentes. · [ler](https://outcomeschool.com/blog/how-does-hyde-work)
- [ ] [Query rewriting](../temas/05-rag.md#query-rewriting): Reescrever ou multiplicar a pergunta antes de buscar. Bom para perguntas vagas de usuários. · [ler](https://outcomeschool.com/blog/how-do-query-rewriting-and-multi-query-retrieval-work)
- [ ] [ColBERT](../temas/05-rag.md#colbert): Busca que compara token a token. Mais precisa e mais cara; para quando o híbrido não basta. · [ler](https://outcomeschool.com/blog/decoding-colbert)
- [ ] [Image embeddings](../temas/05-rag.md#image-embeddings): Vetores para imagens. Para catálogos de produto e documentos visuais. · [ler](https://outcomeschool.com/blog/how-do-image-embeddings-work)
- [ ] [Embedding cache](../temas/05-rag.md#embedding-cache): Não recalcular vetores já calculados. Economia simples na ingestão. · [ler](https://outcomeschool.com/blog/how-does-an-embedding-cache-work)
- [ ] [Semantic cache](../temas/05-rag.md#semantic-cache): Reaproveitar respostas para perguntas parecidas. Corta custo, mas exige cuidado com dados que mudam. · [ler](https://outcomeschool.com/blog/how-does-semantic-caching-work)
- [ ] [Agentic RAG](../temas/05-rag.md#agentic-rag) `visto`: O agente decide quando, onde e quantas vezes buscar. Passo natural quando um RAG fixo não dá conta. · [ler](https://outcomeschool.com/blog/agentic-rag) · [vídeo](https://www.youtube.com/watch?v=6nSegpuWJVw)
- [ ] [GraphRAG](../temas/05-rag.md#graphrag) `visto`: Usar um grafo de conhecimento para perguntas sobre relações. Caro de montar; use quando relações importam. · [ler](https://outcomeschool.com/blog/graphrag)
- [ ] [Vectorless RAG](../temas/05-rag.md#vectorless-rag): RAG sem banco vetorial (navegação, busca por palavra, ferramentas). Às vezes é a solução mais simples. · [ler](https://outcomeschool.com/blog/vectorless-rag)

## Exercício

Escreva 10 políticas curtas e 20 perguntas sobre elas. Compare busca só vetorial com busca híbrida (quantas vezes o trecho certo aparece no top 5). Em seguida, carregue a Olist no DuckDB e escreva 5 perguntas de negócio para um LLM transformar em SQL; confira cada resultado.

## Autoavaliação: eu consigo...

- [ ] Escolher entre colocar no prompt, RAG, text-to-SQL ou fine-tuning.
- [ ] Diagnosticar se o problema está no chunking, na busca ou na resposta.
- [ ] Medir recall da busca e fidelidade da resposta.

## Projeto liberado

- [Analista de dados conversacional (text-to-SQL + MCP)](../projetos/02-analista-de-dados-conversacional/README.md)
- [Assistente de políticas com RAG](../projetos/03-assistente-de-politicas-rag/README.md)

## Onde isso aparece no trabalho de FDE

Passos do fluxo (estudado no M10) que usam estes temas: [02 · Descobrir o caso de uso](../fluxo/02-descobrir.md), [06 · Construir o protótipo](../fluxo/06-prototipo.md), [08 · Hillclimbing nos evals](../fluxo/08-hillclimbing.md)

## Minhas notas

_O que aprendi, dúvidas, o que quero aprofundar._
