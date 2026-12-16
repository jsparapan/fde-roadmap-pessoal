# M1 · Como LLMs funcionam

**Duração:** 1–2 semanas

[← M0](M00-ponto-de-partida.md) · [Plano](README.md) · [M2 →](M02-prompt-e-contexto.md)

> Entender o suficiente do que acontece dentro do modelo para explicar alucinação, limite de contexto, custo e variação de respostas.

## Temas essenciais

- [ ] [LLM](../temas/02-como-llms-funcionam.md#llm) `visto`: Um modelo que prevê o próximo token muito bem. Tudo o mais (agentes, RAG) é construído em volta disso. · [ler](https://outcomeschool.com/blog/large-language-model-llm)
- [ ] [Autoregressive](../temas/02-como-llms-funcionam.md#autoregressive): Gera um token por vez, cada um dependendo dos anteriores. Explica streaming e por que respostas longas custam tempo. · [ler](https://outcomeschool.com/blog/autoregressive-models)
- [ ] [Tokenization](../temas/02-como-llms-funcionam.md#tokenization) `visto`: Texto vira pedaços (tokens). Custo, limite de contexto e erros com números dependem disso. · [ler](https://outcomeschool.com/blog/tokenization-in-llms) · [vídeo](https://www.youtube.com/watch?v=sK2s9I84EVI)
- [ ] [Embeddings](../temas/02-como-llms-funcionam.md#embeddings) `visto`: Significado virando vetor. Pré-requisito direto de busca semântica e RAG. · [ler](https://outcomeschool.com/blog/what-are-embeddings) · [vídeo](https://www.youtube.com/watch?v=LedXW6xl21s)
- [ ] [Context window](../temas/02-como-llms-funcionam.md#context-window) `visto`: Quanto texto o modelo vê de uma vez. Define se cabe o documento inteiro ou se precisa de RAG. · [ler](https://outcomeschool.com/blog/context-window) · [vídeo](https://www.youtube.com/watch?v=CGIhxIaOg3M)
- [ ] [Lost in the middle](../temas/02-como-llms-funcionam.md#lost-in-the-middle): Informação no meio de contextos longos é mais esquecida. Motivo para não "jogar tudo no prompt". · [ler](https://outcomeschool.com/blog/lost-in-the-middle-problem-in-llms)
- [ ] [Hallucination](../temas/02-como-llms-funcionam.md#hallucination) `visto`: Por que o modelo inventa com confiança. Você vai explicar isso em toda primeira reunião. · [ler](https://outcomeschool.com/blog/why-do-llms-hallucinate-the-token-level-explanation)
- [ ] [Temperature](../temas/02-como-llms-funcionam.md#temperature) `visto`: Controla criatividade vs previsibilidade. Para agentes de processo, normalmente baixa. · [ler](https://outcomeschool.com/blog/how-does-temperature-control-llm-output)
- [ ] [Streaming](../temas/02-como-llms-funcionam.md#streaming): Mostrar a resposta enquanto é gerada. Muda a percepção de latência do usuário. · [ler](https://outcomeschool.com/blog/how-does-token-streaming-work)
- [ ] [Softmax](../temas/01-ml-essencial.md#softmax): Transforma pontuações em probabilidades. É o que está por trás da escolha do próximo token. · [ler](https://outcomeschool.com/blog/softmax-function) · [vídeo](https://www.youtube.com/watch?v=2Zx6x01WwWM)
- [ ] [Logits](../temas/01-ml-essencial.md#logits): As pontuações cruas antes do softmax. Útil para entender logprobs e temperatura. · [ler](https://outcomeschool.com/blog/logits-in-machine-learning)

## Complementares (quando sobrar tempo ou o assunto pedir)

- [ ] [Generative AI](../temas/02-como-llms-funcionam.md#generative-ai) `visto`: IA que produz conteúdo novo. Enquadramento geral para conversas com o negócio. · [ler](https://outcomeschool.com/blog/what-is-generative-ai)
- [ ] [Pretraining](../temas/02-como-llms-funcionam.md#pretraining): Como o modelo aprende o mundo a partir de texto. Explica o corte de conhecimento e por que ele não sabe dos dados do cliente. · [ler](https://outcomeschool.com/blog/llm-pretraining)
- [ ] [BPE](../temas/02-como-llms-funcionam.md#bpe): O algoritmo mais comum de tokenização. Explica por que português gasta mais tokens que inglês. · [ler](https://outcomeschool.com/blog/bpe-in-llms)
- [ ] [Cosine similarity](../temas/02-como-llms-funcionam.md#cosine) `visto`: Mede o quão parecidos dois vetores são. É a conta por trás da busca vetorial. · [ler](https://outcomeschool.com/blog/cosine-similarity)
- [ ] [Transformer](../temas/02-como-llms-funcionam.md#transformer): A arquitetura dos LLMs atuais. Saber o desenho geral basta para o FDE. · [ler](https://outcomeschool.com/blog/decoding-transformer-architecture)
- [ ] [Self attention](../temas/02-como-llms-funcionam.md#self-attention): Cada token olha para os outros para entender contexto. Explica o custo de contextos longos. · [ler](https://outcomeschool.com/blog/self-attention-in-transformers)
- [ ] [Evolucao arquitetura](../temas/02-como-llms-funcionam.md#evolucao-arquitetura): Como as arquiteturas mudaram. Contexto histórico; leitura opcional. · [ler](https://outcomeschool.com/blog/evolution-of-llm-architecture)
- [ ] [Greedy beam](../temas/02-como-llms-funcionam.md#greedy-beam): Estratégias para escolher tokens. Ajuda a entender variação entre respostas. · [ler](https://outcomeschool.com/blog/greedy-decoding-vs-beam-search)
- [ ] [Top k top p](../temas/02-como-llms-funcionam.md#top-k-top-p): Outros botões de amostragem. Raramente o gargalo, mas cai em entrevista. · [ler](https://outcomeschool.com/blog/how-do-top-k-and-top-p-sampling-work)
- [ ] [Stop tokens](../temas/02-como-llms-funcionam.md#stop-tokens): Como o modelo sabe parar. Útil ao montar saídas estruturadas. · [ler](https://outcomeschool.com/blog/stop-tokens-in-llms)
- [ ] [Logprobs](../temas/02-como-llms-funcionam.md#logprobs): A confiança do modelo em cada token. Pode virar sinal de "escalar para humano". · [ler](https://outcomeschool.com/blog/logprobs-in-llms)
- [ ] [Machine learning](../temas/01-ml-essencial.md#machine-learning): O que é aprender padrões a partir de dados. Base para separar problemas de previsão (ML) de problemas de julgamento com linguagem (LLM). · [ler](https://outcomeschool.com/blog/machine-learning)
- [ ] [Supervisionado](../temas/01-ml-essencial.md#supervisionado): Com rótulo vs sem rótulo. No mundo FDE: se o cliente tem histórico rotulado, talvez um classificador simples bata um agente. · [ler](https://outcomeschool.com/blog/supervised-vs-unsupervised-learning)
- [ ] [Neural network](../temas/01-ml-essencial.md#neural-network): Camadas de pesos que aprendem. Base conceitual para entender o que há dentro de um LLM. · [ler](https://outcomeschool.com/blog/neural-network)

## Exercício

Três experimentos curtos: (1) conte os tokens do mesmo parágrafo em português e em inglês e calcule a diferença de custo; (2) rode o mesmo prompt 5 vezes com temperatura 0 e 5 com temperatura 1 e anote o que muda; (3) esconda um fato no meio de um texto longo e veja se o modelo o encontra (lost in the middle). Registre em `notas/M01.md`.

## Autoavaliação: eu consigo...

- [ ] Explicar por que um LLM alucina, no nível de tokens.
- [ ] Estimar se um documento cabe no contexto ou se precisa de RAG.
- [ ] Explicar por que português custa mais tokens.
- [ ] Dizer quando usar temperatura baixa.

## Onde isso aparece no trabalho de FDE

Passos do fluxo (estudado no M10) que usam estes temas: [01 · Priorizar o caso de uso](../fluxo/01-priorizar.md), [02 · Descobrir o caso de uso](../fluxo/02-descobrir.md)

## Minhas notas

_O que aprendi, dúvidas, o que quero aprofundar._
