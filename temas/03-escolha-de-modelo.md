# Step 3 · Escolhendo o modelo para o cliente

**Por que importa para o FDE:** Não existe o melhor modelo: depende da tarefa, do orçamento, da latência e de para onde os dados podem ir.

[← Todos os temas](README.md) · [Fluxo de trabalho](../fluxo/README.md)

<a id="slm"></a>
### What are Small Language Models (SLMs)?

[Ler](https://outcomeschool.com/blog/small-language-models-slms)

Modelos pequenos, baratos e rápidos. Bons para classificação e roteamento, e para rodar no ambiente do cliente.

- **Onde estudar:** [M8 · Modelos, latência e custo](../estudo/M08-modelos-latencia-e-custo.md) (essencial)
- **Desbloqueia:** [Distillation](11-fine-tuning.md#distillation), [LLM routing](03-escolha-de-modelo.md#llm-routing)
- **Usado no fluxo:** [01 · Priorizar o caso de uso](../fluxo/01-priorizar.md) (essencial)
- **Pratique em:** [Especialização: destilar a triagem num modelo pequeno](../projetos/07-especializacao-destilacao/README.md)

<a id="lrm"></a>
### What are Large Reasoning Models (LRMs)?

[Ler](https://outcomeschool.com/blog/large-reasoning-models)

Modelos que "pensam" antes de responder. Melhores em julgamento com várias etapas, mais caros e lentos.

- **Onde estudar:** [M8 · Modelos, latência e custo](../estudo/M08-modelos-latencia-e-custo.md) (essencial)
- **Desbloqueia:** [LLM routing](03-escolha-de-modelo.md#llm-routing)
- **Usado no fluxo:** [01 · Priorizar o caso de uso](../fluxo/01-priorizar.md) (essencial)

<a id="test-time-compute"></a>
### What is Test-Time Compute?

[Ler](https://outcomeschool.com/blog/test-time-compute)

Gastar mais processamento na hora da resposta para errar menos. É um botão de custo vs qualidade.

- **Onde estudar:** [M8 · Modelos, latência e custo](../estudo/M08-modelos-latencia-e-custo.md) (complementar)
- **Usado no fluxo:** [01 · Priorizar o caso de uso](../fluxo/01-priorizar.md) (aprofundar)

<a id="moe"></a>
### What is Mixture of Experts (MoE)?

[Ler](https://outcomeschool.com/blog/mixture-of-experts)

Arquitetura que ativa só parte do modelo por token. Importa ao avaliar modelos abertos para self-hosting.

- **Onde estudar:** [M8 · Modelos, latência e custo](../estudo/M08-modelos-latencia-e-custo.md) (complementar)

<a id="multimodal"></a>
### What is Multimodal AI? `visto`

[Ler](https://outcomeschool.com/blog/multimodal-ai)

Modelos que leem imagem, áudio e texto. Abre casos como ler notas fiscais e formulários escaneados.

- **Onde estudar:** [M8 · Modelos, latência e custo](../estudo/M08-modelos-latencia-e-custo.md) (complementar)
- **Usado no fluxo:** [02 · Descobrir o caso de uso](../fluxo/02-descobrir.md) (aprofundar)

<a id="clip"></a>
### How does CLIP work? Connecting Images and Text

[Ler](https://outcomeschool.com/blog/contrastive-language-image-pretraining-clip)

Como imagem e texto vão para o mesmo espaço vetorial. Base para busca por imagem.

- **Onde estudar:** [M8 · Modelos, latência e custo](../estudo/M08-modelos-latencia-e-custo.md) (complementar)

<a id="vlm"></a>
### How does a Vision-Language Model (VLM) work? `visto`

[Ler](https://outcomeschool.com/blog/vision-language-model-vlm)

Modelos que entendem imagens e respondem em texto. Alternativa moderna a pipelines de OCR.

- **Onde estudar:** [M8 · Modelos, latência e custo](../estudo/M08-modelos-latencia-e-custo.md) (complementar)

<a id="llm-routing"></a>
### What is LLM Routing? `visto`

[Ler](https://outcomeschool.com/blog/llm-routing)

Mandar cada pedido para o modelo certo (barato quando dá, forte quando precisa). Alavanca de custo em produção.

- **Onde estudar:** [M8 · Modelos, latência e custo](../estudo/M08-modelos-latencia-e-custo.md) (essencial)
- **Pré-requisitos:** [SLM](03-escolha-de-modelo.md#slm), [LRM](03-escolha-de-modelo.md#lrm)
- **Usado no fluxo:** [01 · Priorizar o caso de uso](../fluxo/01-priorizar.md) (aprofundar), [10 · Rodar em modo sombra](../fluxo/10-modo-sombra.md) (aprofundar), [12 · Planejar o rollout](../fluxo/12-rollout.md) (essencial)
- **Pratique em:** [Produção e operação da plataforma Aurora](../projetos/05-producao-e-operacao/README.md)
