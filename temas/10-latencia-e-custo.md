# Step 10 · Latência e custo em produção

**Por que importa para o FDE:** Demo que leva 10 segundos ou custa caro por caso não chega à produção.

[← Todos os temas](README.md) · [Fluxo de trabalho](../fluxo/README.md)

<a id="inference-optimization"></a>
### LLM Inference Optimization

[Ler](https://outcomeschool.com/blog/llm-inference-optimization) · [Vídeo](https://www.youtube.com/watch?v=jV2sCj4lHYk)

Panorama de como deixar inferência mais rápida e barata.

- **Onde estudar:** [M8 · Modelos, latência e custo](../estudo/M08-modelos-latencia-e-custo.md) (essencial)
- **Usado no fluxo:** [09 · Montar o ambiente de produção](../fluxo/09-ambiente-de-producao.md) (aprofundar), [10 · Rodar em modo sombra](../fluxo/10-modo-sombra.md) (aprofundar)
- **Pratique em:** [Produção e operação da plataforma Aurora](../projetos/05-producao-e-operacao/README.md)

<a id="prefill-decode"></a>
### Prefill vs Decode: LLM Inference Optimization

[Ler](https://outcomeschool.com/blog/prefill-vs-decode-llm-inference-optimization) · [Vídeo](https://www.youtube.com/watch?v=XD8DD4cEHu0)

Ler o prompt vs gerar a resposta: duas fases com custos diferentes. Explica o tempo até o primeiro token.

- **Onde estudar:** [M8 · Modelos, latência e custo](../estudo/M08-modelos-latencia-e-custo.md) (essencial)
- **Pré-requisitos:** [Autoregressive](02-como-llms-funcionam.md#autoregressive)
- **Desbloqueia:** [Speculative decoding](10-latencia-e-custo.md#speculative-decoding), [PD disaggregation](10-latencia-e-custo.md#pd-disaggregation), [Latency budget](13-agente-de-voz.md#latency-budget)
- **Usado no fluxo:** [10 · Rodar em modo sombra](../fluxo/10-modo-sombra.md) (aprofundar)
- **Pratique em:** [Produção e operação da plataforma Aurora](../projetos/05-producao-e-operacao/README.md)

<a id="gpu-memory"></a>
### How does an LLM use GPU memory? `visto`

[Ler](https://outcomeschool.com/blog/llm-gpu-memory)

Pesos, KV cache e ativações disputando memória. Essencial para dimensionar self-hosting.

- **Onde estudar:** [M8 · Modelos, latência e custo](../estudo/M08-modelos-latencia-e-custo.md) (complementar)
- **Pré-requisitos:** [KV cache](10-latencia-e-custo.md#kv-cache)
- **Usado no fluxo:** [04 · Desenhar a plataforma do agente](../fluxo/04-plataforma.md) (aprofundar)

<a id="kv-cache"></a>
### What is KV Cache in LLMs?

[Ler](https://outcomeschool.com/blog/kv-cache-in-llms)

Guardar cálculos de tokens anteriores. Base do prompt caching.

- **Onde estudar:** [M8 · Modelos, latência e custo](../estudo/M08-modelos-latencia-e-custo.md) (essencial)
- **Pré-requisitos:** [Self attention](02-como-llms-funcionam.md#self-attention)
- **Desbloqueia:** [Prompt caching](04-prompt-e-contexto.md#prompt-caching), [Paged attention](10-latencia-e-custo.md#paged-attention), [Continuous batching](10-latencia-e-custo.md#continuous-batching), [GPU memory](10-latencia-e-custo.md#gpu-memory)

<a id="paged-attention"></a>
### What is Paged Attention in LLMs?

[Ler](https://outcomeschool.com/blog/paged-attention-in-llms)

Gerenciar o KV cache em páginas. Ideia central do vLLM.

- **Onde estudar:** [Especialização: Plataforma e inferência](../caminhos/especializacoes.md#infra)
- **Pré-requisitos:** [KV cache](10-latencia-e-custo.md#kv-cache)
- **Desbloqueia:** [vLLM](10-latencia-e-custo.md#vllm)

<a id="continuous-batching"></a>
### What is Continuous Batching in LLMs?

[Ler](https://outcomeschool.com/blog/continuous-batching-in-llms)

Atender vários pedidos ao mesmo tempo sem esperar o lote fechar. Throughput em servidores próprios.

- **Onde estudar:** [Especialização: Plataforma e inferência](../caminhos/especializacoes.md#infra)
- **Pré-requisitos:** [KV cache](10-latencia-e-custo.md#kv-cache)
- **Desbloqueia:** [vLLM](10-latencia-e-custo.md#vllm)

<a id="speculative-decoding"></a>
### What is Speculative Decoding?

[Ler](https://outcomeschool.com/blog/speculative-decoding)

Um modelo pequeno chuta e o grande confirma. Ganha velocidade sem perder qualidade.

- **Onde estudar:** [Especialização: Plataforma e inferência](../caminhos/especializacoes.md#infra)
- **Pré-requisitos:** [Prefill decode](10-latencia-e-custo.md#prefill-decode)

<a id="pd-disaggregation"></a>
### What is Prefill-Decode Disaggregation in LLM Inference?

[Ler](https://outcomeschool.com/blog/prefill-decode-disaggregation)

Separar as duas fases em máquinas diferentes. Tema de infra avançada.

- **Onde estudar:** [Especialização: Plataforma e inferência](../caminhos/especializacoes.md#infra)
- **Pré-requisitos:** [Prefill decode](10-latencia-e-custo.md#prefill-decode)

<a id="quantization"></a>
### How does Model Quantization work? `visto`

[Ler](https://outcomeschool.com/blog/how-does-model-quantization-work)

Usar números menores nos pesos para caber em menos memória. Troca um pouco de qualidade por custo.

- **Onde estudar:** [M8 · Modelos, latência e custo](../estudo/M08-modelos-latencia-e-custo.md) (essencial)
- **Desbloqueia:** [GGUF](10-latencia-e-custo.md#gguf), [QLoRA](11-fine-tuning.md#qlora)
- **Usado no fluxo:** [13 · Manter o agente](../fluxo/13-manter.md) (aprofundar)
- **Pratique em:** [Especialização: destilar a triagem num modelo pequeno](../projetos/07-especializacao-destilacao/README.md)

<a id="gguf"></a>
### How does GGUF work? `visto`

[Ler](https://outcomeschool.com/blog/how-does-gguf-work)

Formato de modelo quantizado para rodar localmente. Você usou na trilha de fine-tuning.

- **Onde estudar:** [Especialização: Plataforma e inferência](../caminhos/especializacoes.md#infra)
- **Pré-requisitos:** [Quantization](10-latencia-e-custo.md#quantization)
- **Desbloqueia:** [llama.cpp](10-latencia-e-custo.md#llama-cpp)
- **Pratique em:** [Especialização: destilar a triagem num modelo pequeno](../projetos/07-especializacao-destilacao/README.md)

<a id="llama-cpp"></a>
### How does llama.cpp run LLMs on everyday hardware? `visto`

[Ler](https://outcomeschool.com/blog/how-does-llama-cpp-run-llms-on-everyday-hardware)

Rodar modelos em CPU e máquinas comuns. Útil para demos on-premises.

- **Onde estudar:** [Especialização: Plataforma e inferência](../caminhos/especializacoes.md#infra)
- **Pré-requisitos:** [GGUF](10-latencia-e-custo.md#gguf)
- **Desbloqueia:** [Ollama](10-latencia-e-custo.md#ollama)

<a id="ollama"></a>
### How does Ollama work? `visto`

[Ler](https://outcomeschool.com/blog/how-does-ollama-work)

Jeito simples de rodar modelos abertos localmente.

- **Onde estudar:** [M8 · Modelos, latência e custo](../estudo/M08-modelos-latencia-e-custo.md) (complementar)
- **Pré-requisitos:** [llama.cpp](10-latencia-e-custo.md#llama-cpp)
- **Pratique em:** [Especialização: destilar a triagem num modelo pequeno](../projetos/07-especializacao-destilacao/README.md)

<a id="vllm"></a>
### How does vLLM work? `visto`

[Ler](https://outcomeschool.com/blog/how-does-vllm-work)

Servidor de inferência de alto desempenho. O padrão quando o cliente hospeda o próprio modelo.

- **Onde estudar:** [M8 · Modelos, latência e custo](../estudo/M08-modelos-latencia-e-custo.md) (complementar)
- **Pré-requisitos:** [Paged attention](10-latencia-e-custo.md#paged-attention), [Continuous batching](10-latencia-e-custo.md#continuous-batching)
- **Usado no fluxo:** [04 · Desenhar a plataforma do agente](../fluxo/04-plataforma.md) (aprofundar), [13 · Manter o agente](../fluxo/13-manter.md) (aprofundar)
- **Pratique em:** [Especialização: destilar a triagem num modelo pequeno](../projetos/07-especializacao-destilacao/README.md)

<a id="sglang"></a>
### How does SGLang work?

[Ler](https://outcomeschool.com/blog/how-does-sglang-work)

Outro motor de serving, forte em saídas estruturadas.

- **Onde estudar:** [Especialização: Plataforma e inferência](../caminhos/especializacoes.md#infra)

<a id="tensorrt-llm"></a>
### How does TensorRT-LLM work?

[Ler](https://outcomeschool.com/blog/how-does-tensorrt-llm-work)

Motor da NVIDIA para máximo desempenho em GPUs dela.

- **Onde estudar:** [Especialização: Plataforma e inferência](../caminhos/especializacoes.md#infra)
