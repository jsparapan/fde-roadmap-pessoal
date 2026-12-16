# P3 · Assistente de políticas com RAG

**Nível:** Intermediário · **Duração estimada:** 2–3 semanas

[← Projetos](../README.md)

**Antes de começar, termine:** [M6 · RAG e dados estruturados](../../estudo/M06-rag-e-dados.md)

## O problema do cliente

Atendentes da Aurora perdem tempo procurando regras de troca, reembolso, garantia e direitos do consumidor espalhadas em PDFs e páginas internas, e erram quando a regra mudou.

## A lição de FDE

Implementar de verdade o que você estudou de RAG: ingestão robusta, busca híbrida, reranking, contextual retrieval, citações e, principalmente, avaliar busca e resposta separadamente. Esta base vira uma ferramenta do agente do P4.

## Passos do fluxo exercitados

- [02 · Descobrir o caso de uso](../../fluxo/02-descobrir.md)
- [06 · Construir o protótipo](../../fluxo/06-prototipo.md)
- [07 · Criar os evals](../../fluxo/07-evals.md)
- [08 · Hillclimbing nos evals](../../fluxo/08-hillclimbing.md)

## Temas que você vai aplicar

[RAG](../../temas/05-rag.md#rag) `visto`, [Chunking](../../temas/05-rag.md#chunking) `visto`, [Contextual retrieval](../../temas/05-rag.md#contextual-retrieval), [Hybrid search](../../temas/05-rag.md#hybrid-search) `visto`, [BM25](../../temas/05-rag.md#bm25) `visto`, [Embedding model](../../temas/05-rag.md#embedding-model) `visto`, [Vector db](../../temas/05-rag.md#vector-db) `visto`, [Reranker](../../temas/05-rag.md#reranker) `visto`, [Query rewriting](../../temas/05-rag.md#query-rewriting), [RAG evaluation](../../temas/08-avaliacao-e-observabilidade.md#rag-evaluation) `visto`, [OCR](../../temas/05-rag.md#ocr) `visto`, [Hallucination](../../temas/02-como-llms-funcionam.md#hallucination) `visto`

## Dados

Textos públicos de legislação do consumidor (ex.: Código de Defesa do Consumidor) + 10–15 políticas internas fictícias da Aurora escritas por você, em versões diferentes (inclusive uma política revogada), e alguns PDFs escaneados.

## Entregáveis

- [ ] Pipeline de ingestão (PDF, HTML, escaneado com OCR)
- [ ] Índice híbrido com reranker
- [ ] Respostas com citação do trecho e da versão da política
- [ ] Golden dataset de ~60 perguntas com trechos esperados
- [ ] Relatório comparando: só vetores vs híbrido vs híbrido + reranker vs + contextual retrieval

## Roteiro de implementação

1. [ ] Escrever as políticas fictícias com datas de vigência (inclua conflitos de propósito).
2. [ ] Ingestão: extração, OCR dos escaneados, chunking; guardar metadados (documento, versão, vigência).
3. [ ] Golden dataset: pergunta → trechos que deveriam ser achados → resposta esperada.
4. [ ] Medir busca primeiro (recall@k) com só vetores.
5. [ ] Adicionar BM25 (híbrido), depois reranker, depois contextual retrieval; medir cada passo.
6. [ ] Geração com citações obrigatórias e recusa quando não houver base.
7. [ ] Avaliar resposta (fidelidade ao trecho, correção) com corretor por modelo + rubrica.
8. [ ] Expor como servidor MCP `aurora-politicas` com a ferramenta `buscar_politica_vigente`.

## Pronto quando

- [ ] Tabela de ganhos por técnica no README
- [ ] Nunca cita política revogada nos testes
- [ ] Responde "não sei" quando não há base

## Stack sugerida

Python, Qdrant ou pgvector, um reranker, Docling ou similar para PDFs, API do Claude. (Sugestão; troque pelo que fizer sentido.)

## Extensões

- Comparar com uma versão sem banco vetorial (vectorless).
- Testar GraphRAG em perguntas sobre relações entre políticas.

## Diário do projeto

| Data | Versão | Nota no eval | O que mudei | Próximo passo |
|---|---|---|---|---|
| | v1 | | | |
