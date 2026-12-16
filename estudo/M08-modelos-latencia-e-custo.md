# M8 · Modelos, latência e custo

**Duração:** 1 semana

[← M7](M07-seguranca-e-confianca.md) · [Plano](README.md) · [M9 →](M09-producao-e-system-design.md)

> Escolher o modelo certo para cada tarefa e explicar onde estão o tempo e o dinheiro de uma chamada.

## Temas essenciais

- [ ] [SLM](../temas/03-escolha-de-modelo.md#slm): Modelos pequenos, baratos e rápidos. Bons para classificação e roteamento, e para rodar no ambiente do cliente. · [ler](https://outcomeschool.com/blog/small-language-models-slms)
- [ ] [LRM](../temas/03-escolha-de-modelo.md#lrm): Modelos que "pensam" antes de responder. Melhores em julgamento com várias etapas, mais caros e lentos. · [ler](https://outcomeschool.com/blog/large-reasoning-models)
- [ ] [LLM routing](../temas/03-escolha-de-modelo.md#llm-routing) `visto`: Mandar cada pedido para o modelo certo (barato quando dá, forte quando precisa). Alavanca de custo em produção. · [ler](https://outcomeschool.com/blog/llm-routing)
- [ ] [Inference optimization](../temas/10-latencia-e-custo.md#inference-optimization): Panorama de como deixar inferência mais rápida e barata. · [ler](https://outcomeschool.com/blog/llm-inference-optimization) · [vídeo](https://www.youtube.com/watch?v=jV2sCj4lHYk)
- [ ] [Prefill decode](../temas/10-latencia-e-custo.md#prefill-decode): Ler o prompt vs gerar a resposta: duas fases com custos diferentes. Explica o tempo até o primeiro token. · [ler](https://outcomeschool.com/blog/prefill-vs-decode-llm-inference-optimization) · [vídeo](https://www.youtube.com/watch?v=XD8DD4cEHu0)
- [ ] [KV cache](../temas/10-latencia-e-custo.md#kv-cache): Guardar cálculos de tokens anteriores. Base do prompt caching. · [ler](https://outcomeschool.com/blog/kv-cache-in-llms)
- [ ] [Quantization](../temas/10-latencia-e-custo.md#quantization) `visto`: Usar números menores nos pesos para caber em menos memória. Troca um pouco de qualidade por custo. · [ler](https://outcomeschool.com/blog/how-does-model-quantization-work)

## Complementares (quando sobrar tempo ou o assunto pedir)

- [ ] [Test time compute](../temas/03-escolha-de-modelo.md#test-time-compute): Gastar mais processamento na hora da resposta para errar menos. É um botão de custo vs qualidade. · [ler](https://outcomeschool.com/blog/test-time-compute)
- [ ] [MoE](../temas/03-escolha-de-modelo.md#moe): Arquitetura que ativa só parte do modelo por token. Importa ao avaliar modelos abertos para self-hosting. · [ler](https://outcomeschool.com/blog/mixture-of-experts)
- [ ] [Multimodal](../temas/03-escolha-de-modelo.md#multimodal) `visto`: Modelos que leem imagem, áudio e texto. Abre casos como ler notas fiscais e formulários escaneados. · [ler](https://outcomeschool.com/blog/multimodal-ai)
- [ ] [CLIP](../temas/03-escolha-de-modelo.md#clip): Como imagem e texto vão para o mesmo espaço vetorial. Base para busca por imagem. · [ler](https://outcomeschool.com/blog/contrastive-language-image-pretraining-clip)
- [ ] [VLM](../temas/03-escolha-de-modelo.md#vlm) `visto`: Modelos que entendem imagens e respondem em texto. Alternativa moderna a pipelines de OCR. · [ler](https://outcomeschool.com/blog/vision-language-model-vlm)
- [ ] [GPU memory](../temas/10-latencia-e-custo.md#gpu-memory) `visto`: Pesos, KV cache e ativações disputando memória. Essencial para dimensionar self-hosting. · [ler](https://outcomeschool.com/blog/llm-gpu-memory)
- [ ] [Ollama](../temas/10-latencia-e-custo.md#ollama) `visto`: Jeito simples de rodar modelos abertos localmente. · [ler](https://outcomeschool.com/blog/how-does-ollama-work)
- [ ] [vLLM](../temas/10-latencia-e-custo.md#vllm) `visto`: Servidor de inferência de alto desempenho. O padrão quando o cliente hospeda o próprio modelo. · [ler](https://outcomeschool.com/blog/how-does-vllm-work)

## Exercício

Rode o eval do M3 com um modelo pequeno e um grande. Calcule custo por 1.000 mensagens e latência média, e escreva meia página recomendando um deles (ou roteamento entre os dois) como se fosse para o cliente.

## Autoavaliação: eu consigo...

- [ ] Recomendar um modelo com base em qualidade, custo, latência e restrição de dados.
- [ ] Explicar tempo até o primeiro token e o que o reduz.
- [ ] Dizer quando quantizar e o que se perde.

## Onde isso aparece no trabalho de FDE

Passos do fluxo (estudado no M10) que usam estes temas: [06 · Construir o protótipo](../fluxo/06-prototipo.md), [10 · Rodar em modo sombra](../fluxo/10-modo-sombra.md)

## Minhas notas

_O que aprendi, dúvidas, o que quero aprofundar._
