# Step 12 · System design e infraestrutura

**Por que importa para o FDE:** Para sentar com os arquitetos do cliente, desenhar o sistema inteiro e recomendar onde ele roda.

[← Todos os temas](README.md) · [Fluxo de trabalho](../fluxo/README.md)

<a id="ai-system-design"></a>
### AI System Design (guia externo)

[Ler](https://github.com/amitshekhariitbhu/ai-system-design)

Guia passo a passo de desenho de sistemas de IA, do mesmo autor. Base para a entrevista de system design.

- **Onde estudar:** [M9 · Produção e system design](../estudo/M09-producao-e-system-design.md) (essencial)

<a id="model-serving"></a>
### How does Model Serving work? `visto`

[Ler](https://outcomeschool.com/blog/model-serving)

Colocar um modelo atrás de uma API confiável e escalável.

- **Onde estudar:** [M9 · Produção e system design](../estudo/M09-producao-e-system-design.md) (essencial)
- **Usado no fluxo:** [04 · Desenhar a plataforma do agente](../fluxo/04-plataforma.md) (aprofundar), [09 · Montar o ambiente de produção](../fluxo/09-ambiente-de-producao.md) (essencial)
- **Pratique em:** [Produção e operação da plataforma Aurora](../projetos/05-producao-e-operacao/README.md)

<a id="llm-gateway"></a>
### How does an LLM Gateway work?

[Ler](https://outcomeschool.com/blog/llm-gateway)

Uma porta única para modelos: roteamento, limites, custos e logs. Peça típica da plataforma compartilhada.

- **Onde estudar:** [M9 · Produção e system design](../estudo/M09-producao-e-system-design.md) (essencial)
- **Usado no fluxo:** [04 · Desenhar a plataforma do agente](../fluxo/04-plataforma.md) (aprofundar), [09 · Montar o ambiente de produção](../fluxo/09-ambiente-de-producao.md) (essencial)
- **Pratique em:** [Produção e operação da plataforma Aurora](../projetos/05-producao-e-operacao/README.md)

<a id="gpu"></a>
### How does a GPU work for Deep Learning?

[Ler](https://outcomeschool.com/blog/how-does-a-gpu-work-for-deep-learning)

Por que GPU é o hardware de IA.

- **Onde estudar:** [Especialização: Plataforma e inferência](../caminhos/especializacoes.md#infra)

<a id="cuda"></a>
### How do CUDA Kernels work?

[Ler](https://outcomeschool.com/blog/how-do-cuda-kernels-work)

O código que roda na GPU. Nível de infra profunda.

- **Onde estudar:** [Especialização: Plataforma e inferência](../caminhos/especializacoes.md#infra)

<a id="tpu"></a>
### How does a Google TPU work?

[Ler](https://outcomeschool.com/blog/how-does-a-google-tpu-work)

O acelerador do Google. Relevante em clientes GCP.

- **Onde estudar:** [Especialização: Plataforma e inferência](../caminhos/especializacoes.md#infra)

<a id="lpu"></a>
### How does an LPU work?

[Ler](https://outcomeschool.com/blog/how-does-an-lpu-work)

Hardware focado em inferência rápida.

- **Onde estudar:** [Especialização: Plataforma e inferência](../caminhos/especializacoes.md#infra)

<a id="npu"></a>
### How does an NPU work?

[Ler](https://outcomeschool.com/blog/neural-processing-unit-npu)

Aceleradores em dispositivos. Para casos on-device.

- **Onde estudar:** [Especialização: Plataforma e inferência](../caminhos/especializacoes.md#infra)

<a id="cloud-vs-device"></a>
### Cloud vs On-device Model Deployment

[Ler](https://outcomeschool.com/blog/cloud-vs-on-device-model-deployment)

Onde o modelo roda e por quê. Entra na decisão de hospedagem do Passo 04.

- **Onde estudar:** [M9 · Produção e system design](../estudo/M09-producao-e-system-design.md) (essencial)
- **Usado no fluxo:** [04 · Desenhar a plataforma do agente](../fluxo/04-plataforma.md) (essencial)

<a id="shadow-deployment"></a>
### How does shadow deployment work?

[Ler](https://outcomeschool.com/blog/shadow-deployment)

Rodar o novo sistema em paralelo sem agir. É exatamente o Passo 10 do fluxo.

- **Onde estudar:** [M9 · Produção e system design](../estudo/M09-producao-e-system-design.md) (essencial)
- **Pré-requisitos:** [Agent evaluation](08-avaliacao-e-observabilidade.md#agent-evaluation), [Observability](08-avaliacao-e-observabilidade.md#observability)
- **Usado no fluxo:** [10 · Rodar em modo sombra](../fluxo/10-modo-sombra.md) (essencial)
- **Pratique em:** [Agente de análise de reembolso (fluxo completo)](../projetos/04-agente-de-reembolso/README.md)

<a id="llmops"></a>
### How do LLMOps and MLOps differ?

[Ler](https://outcomeschool.com/blog/llmops-vs-mlops)

Operar sistemas com LLM: versões de prompt, evals de regressão, custo. É o dia a dia do Passo 13.

- **Onde estudar:** [M9 · Produção e system design](../estudo/M09-producao-e-system-design.md) (essencial)
- **Pré-requisitos:** [LLM evaluation](08-avaliacao-e-observabilidade.md#llm-evaluation), [Observability](08-avaliacao-e-observabilidade.md#observability)
- **Usado no fluxo:** [04 · Desenhar a plataforma do agente](../fluxo/04-plataforma.md) (aprofundar), [09 · Montar o ambiente de produção](../fluxo/09-ambiente-de-producao.md) (aprofundar), [11 · Fechar a aprovação de go-live](../fluxo/11-go-live.md) (essencial), [13 · Manter o agente](../fluxo/13-manter.md) (essencial)
- **Pratique em:** [Produção e operação da plataforma Aurora](../projetos/05-producao-e-operacao/README.md)
