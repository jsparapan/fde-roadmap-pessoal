# Step 11 · Fine-tuning e customização de modelos

**Por que importa para o FDE:** Para quando prompt e RAG não bastam, ou quando o cliente quer um modelo menor que imite um maior. Saber quando NÃO treinar é metade do valor.

[← Todos os temas](README.md) · [Fluxo de trabalho](../fluxo/README.md)

<a id="fine-tuning"></a>
### How does Fine-Tuning work? `visto`

[Ler](https://outcomeschool.com/blog/how-does-fine-tuning-work)

Continuar o treino com dados do cliente para ajustar comportamento ou formato.

- **Onde estudar:** [Especialização: Customização de modelos](../caminhos/especializacoes.md#customizacao)
- **Pré-requisitos:** [Gradient descent](01-ml-essencial.md#gradient-descent), [Train/val/test split](01-ml-essencial.md#split)
- **Desbloqueia:** [LoRA](11-fine-tuning.md#lora), [Distillation](11-fine-tuning.md#distillation), [RAG vs fine-tuning](11-fine-tuning.md#rag-vs-ft)
- **Usado no fluxo:** [08 · Hillclimbing nos evals](../fluxo/08-hillclimbing.md) (aprofundar)
- **Pratique em:** [Especialização: destilar a triagem num modelo pequeno](../projetos/07-especializacao-destilacao/README.md)

<a id="rag-vs-ft"></a>
### RAG vs Fine-Tuning `visto`

[Ler](https://outcomeschool.com/blog/rag-vs-fine-tuning)

RAG para conhecimento que muda; fine-tuning para comportamento estável. Pergunta clássica da primeira reunião.

- **Onde estudar:** [M6 · RAG e dados estruturados](../estudo/M06-rag-e-dados.md) (essencial)
- **Pré-requisitos:** [RAG](05-rag.md#rag), [Fine tuning](11-fine-tuning.md#fine-tuning)
- **Usado no fluxo:** [01 · Priorizar o caso de uso](../fluxo/01-priorizar.md) (essencial)
- **Pratique em:** [Especialização: destilar a triagem num modelo pequeno](../projetos/07-especializacao-destilacao/README.md)

<a id="instruction-tuning"></a>
### How does Instruction Tuning work?

[Ler](https://outcomeschool.com/blog/instruction-tuning)

Treinar o modelo para seguir instruções. Explica por que modelos de chat se comportam como se comportam.

- **Onde estudar:** [Especialização: Customização de modelos](../caminhos/especializacoes.md#customizacao)

<a id="lora"></a>
### What is LoRA (Low-Rank Adaptation)? `visto`

[Ler](https://outcomeschool.com/blog/lora-low-rank-adaptation-of-llms)

Treinar só pequenas matrizes extras. Fine-tuning barato.

- **Onde estudar:** [Especialização: Customização de modelos](../caminhos/especializacoes.md#customizacao)
- **Pré-requisitos:** [Fine tuning](11-fine-tuning.md#fine-tuning)
- **Desbloqueia:** [QLoRA](11-fine-tuning.md#qlora)
- **Pratique em:** [Especialização: destilar a triagem num modelo pequeno](../projetos/07-especializacao-destilacao/README.md)

<a id="qlora"></a>
### How does QLoRA fine-tune on one GPU? `visto`

[Ler](https://outcomeschool.com/blog/quantized-low-rank-adaptation-qlora)

LoRA sobre modelo quantizado. Cabe numa GPU só.

- **Onde estudar:** [Especialização: Customização de modelos](../caminhos/especializacoes.md#customizacao)
- **Pré-requisitos:** [LoRA](11-fine-tuning.md#lora), [Quantization](10-latencia-e-custo.md#quantization)
- **Pratique em:** [Especialização: destilar a triagem num modelo pequeno](../projetos/07-especializacao-destilacao/README.md)

<a id="prefix-tuning"></a>
### How does Prefix Tuning work?

[Ler](https://outcomeschool.com/blog/how-does-prefix-tuning-work)

Outra forma leve de adaptação. Saiba que existe.

- **Onde estudar:** [Especialização: Customização de modelos](../caminhos/especializacoes.md#customizacao)

<a id="distillation"></a>
### How does Knowledge Distillation work?

[Ler](https://outcomeschool.com/blog/how-does-knowledge-distillation-work)

Um modelo grande ensina um pequeno. Caminho para cortar custo em tarefas de alto volume.

- **Onde estudar:** [Especialização: Customização de modelos](../caminhos/especializacoes.md#customizacao)
- **Pré-requisitos:** [Fine tuning](11-fine-tuning.md#fine-tuning), [SLM](03-escolha-de-modelo.md#slm)
- **Usado no fluxo:** [13 · Manter o agente](../fluxo/13-manter.md) (aprofundar)
- **Pratique em:** [Especialização: destilar a triagem num modelo pequeno](../projetos/07-especializacao-destilacao/README.md)

<a id="synthetic-data"></a>
### How does Synthetic Data train LLMs? `visto`

[Ler](https://outcomeschool.com/blog/synthetic-data-for-llms)

Dados gerados por modelos para treinar. No fluxo da Anthropic, evitado em evals além do protótipo.

- **Onde estudar:** [M3 · Avaliação (evals)](../estudo/M03-avaliacao.md) (complementar)
- **Usado no fluxo:** [07 · Criar os evals](../fluxo/07-evals.md) (aprofundar)
- **Pratique em:** [Especialização: destilar a triagem num modelo pequeno](../projetos/07-especializacao-destilacao/README.md)

<a id="continual-learning"></a>
### What is Continual Learning in LLMs?

[Ler](https://outcomeschool.com/blog/continual-learning-in-llms)

Aprender coisas novas sem esquecer as antigas.

- **Onde estudar:** [Especialização: Customização de modelos](../caminhos/especializacoes.md#customizacao)
- **Usado no fluxo:** [13 · Manter o agente](../fluxo/13-manter.md) (aprofundar)

<a id="rlhf"></a>
### What is RLHF?

[Ler](https://outcomeschool.com/blog/reinforcement-learning-from-human-feedback-rlhf)

Ajustar o modelo com preferência humana. Contexto de como os modelos são treinados.

- **Onde estudar:** [Especialização: Customização de modelos](../caminhos/especializacoes.md#customizacao)
- **Pré-requisitos:** [Reinforcement learning](01-ml-essencial.md#reinforcement-learning)
- **Desbloqueia:** [DPO](11-fine-tuning.md#dpo)

<a id="dpo"></a>
### What is Direct Preference Optimization (DPO)?

[Ler](https://outcomeschool.com/blog/direct-preference-optimization-dpo)

Alternativa mais simples ao RLHF.

- **Onde estudar:** [Especialização: Customização de modelos](../caminhos/especializacoes.md#customizacao)
- **Pré-requisitos:** [RLHF](11-fine-tuning.md#rlhf)
