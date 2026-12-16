# Step 1 · IA e Machine Learning essenciais

**Por que importa para o FDE:** Para conversar com o time de dados do cliente, saber quando ML clássico resolve melhor que um LLM e medir se um modelo é bom.

[← Todos os temas](README.md) · [Fluxo de trabalho](../fluxo/README.md)

<a id="machine-learning"></a>
### What is Machine Learning?

[Ler](https://outcomeschool.com/blog/machine-learning)

O que é aprender padrões a partir de dados. Base para separar problemas de previsão (ML) de problemas de julgamento com linguagem (LLM).

- **Onde estudar:** [M1 · Como LLMs funcionam](../estudo/M01-como-llms-funcionam.md) (complementar)
- **Usado no fluxo:** [01 · Priorizar o caso de uso](../fluxo/01-priorizar.md) (essencial)

<a id="supervisionado"></a>
### Supervised vs Unsupervised Learning

[Ler](https://outcomeschool.com/blog/supervised-vs-unsupervised-learning)

Com rótulo vs sem rótulo. No mundo FDE: se o cliente tem histórico rotulado, talvez um classificador simples bata um agente.

- **Onde estudar:** [M1 · Como LLMs funcionam](../estudo/M01-como-llms-funcionam.md) (complementar)
- **Usado no fluxo:** [01 · Priorizar o caso de uso](../fluxo/01-priorizar.md) (essencial)

<a id="feature-engineering"></a>
### What is Feature Engineering in Machine Learning?

[Ler](https://outcomeschool.com/blog/feature-engineering) · [Vídeo](https://www.youtube.com/watch?v=QLlywrWuXag)

Transformar dados brutos em sinais úteis. Você já faz isso como analytics engineer; aqui é o mesmo raciocínio aplicado a modelos.

- **Onde estudar:** [Especialização: Fundamentos de ML](../caminhos/especializacoes.md#ml)

<a id="one-hot"></a>
### What is One-hot Encoding in Machine Learning?

[Ler](https://outcomeschool.com/blog/one-hot-encoding) · [Vídeo](https://www.youtube.com/watch?v=6AmedU5i9go)

Como categorias viram números. Detalhe técnico útil para entender por que embeddings foram um salto.

- **Onde estudar:** [Especialização: Fundamentos de ML](../caminhos/especializacoes.md#ml)

<a id="split"></a>
### Why do we split data into train, validation, and test sets?

[Ler](https://outcomeschool.com/blog/train-validation-test-split)

Separar dados para não se enganar. É a mesma ideia do conjunto de avaliação "guardado" que nunca entra no hillclimbing.

- **Onde estudar:** [M3 · Avaliação (evals)](../estudo/M03-avaliacao.md) (essencial)
- **Desbloqueia:** [Fine tuning](11-fine-tuning.md#fine-tuning)
- **Usado no fluxo:** [07 · Criar os evals](../fluxo/07-evals.md) (essencial)
- **Pratique em:** [Triagem de mensagens de clientes](../projetos/01-triagem-de-mensagens/README.md)

<a id="bias-variance"></a>
### How does the Bias-Variance Tradeoff work?

[Ler](https://outcomeschool.com/blog/bias-variance-tradeoff)

Modelo simples demais erra sempre; complexo demais decora. Ajuda a reconhecer quando um prompt está "decorando" o conjunto de eval.

- **Onde estudar:** [M3 · Avaliação (evals)](../estudo/M03-avaliacao.md) (complementar)
- **Usado no fluxo:** [07 · Criar os evals](../fluxo/07-evals.md) (aprofundar)

<a id="epoch-batch"></a>
### What are Epoch, Batch, Batch Size, and Iteration in Machine Learning?

[Ler](https://outcomeschool.com/blog/epoch-batch-and-iteration) · [Vídeo](https://www.youtube.com/watch?v=NFLlXE-6vno)

Vocabulário de treino. Necessário só quando a conversa chega em fine-tuning.

- **Onde estudar:** [Especialização: Fundamentos de ML](../caminhos/especializacoes.md#ml)

<a id="confusion-matrix"></a>
### How does a confusion matrix work?

[Ler](https://outcomeschool.com/blog/confusion-matrix)

Tabela de acertos e erros por tipo. É a forma mais clara de mostrar ao cliente onde o agente erra.

- **Onde estudar:** [M3 · Avaliação (evals)](../estudo/M03-avaliacao.md) (essencial)
- **Desbloqueia:** [Precision/recall](01-ml-essencial.md#precision-recall)
- **Usado no fluxo:** [02 · Descobrir o caso de uso](../fluxo/02-descobrir.md) (essencial), [05 · Desenhar os critérios de aceite](../fluxo/05-criterios-de-aceite.md) (essencial), [07 · Criar os evals](../fluxo/07-evals.md) (aprofundar)
- **Pratique em:** [Triagem de mensagens de clientes](../projetos/01-triagem-de-mensagens/README.md)

<a id="precision-recall"></a>
### Precision vs Recall

[Ler](https://outcomeschool.com/blog/precision-vs-recall)

Falso alarme vs erro que passou. Em setor regulado, deixar passar costuma custar mais: isso define o peso dos seus corretores.

- **Onde estudar:** [M3 · Avaliação (evals)](../estudo/M03-avaliacao.md) (essencial)
- **Pré-requisitos:** [Confusion matrix](01-ml-essencial.md#confusion-matrix)
- **Desbloqueia:** [LLM evaluation](08-avaliacao-e-observabilidade.md#llm-evaluation)
- **Usado no fluxo:** [02 · Descobrir o caso de uso](../fluxo/02-descobrir.md) (essencial), [05 · Desenhar os critérios de aceite](../fluxo/05-criterios-de-aceite.md) (essencial), [07 · Criar os evals](../fluxo/07-evals.md) (essencial)
- **Pratique em:** [Triagem de mensagens de clientes](../projetos/01-triagem-de-mensagens/README.md)

<a id="neural-network"></a>
### What is a Neural Network and How Does It Work?

[Ler](https://outcomeschool.com/blog/neural-network)

Camadas de pesos que aprendem. Base conceitual para entender o que há dentro de um LLM.

- **Onde estudar:** [M1 · Como LLMs funcionam](../estudo/M01-como-llms-funcionam.md) (complementar)
- **Desbloqueia:** [LLM](02-como-llms-funcionam.md#llm), [Transformer](02-como-llms-funcionam.md#transformer)

<a id="activation"></a>
### What are Activation Functions in Neural Networks?

[Ler](https://outcomeschool.com/blog/activation-functions)

Sigmoid, ReLU, softmax: as não linearidades. Teoria de fundo; leia por cima.

- **Onde estudar:** [Especialização: Fundamentos de ML](../caminhos/especializacoes.md#ml)

<a id="softmax"></a>
### What is the Softmax Function and How Does It Work?

[Ler](https://outcomeschool.com/blog/softmax-function) · [Vídeo](https://www.youtube.com/watch?v=2Zx6x01WwWM)

Transforma pontuações em probabilidades. É o que está por trás da escolha do próximo token.

- **Onde estudar:** [M1 · Como LLMs funcionam](../estudo/M01-como-llms-funcionam.md) (essencial)
- **Desbloqueia:** [LLM](02-como-llms-funcionam.md#llm), [Hallucination](02-como-llms-funcionam.md#hallucination), [Temperature](02-como-llms-funcionam.md#temperature)

<a id="logits"></a>
### What are Logits in Machine Learning?

[Ler](https://outcomeschool.com/blog/logits-in-machine-learning)

As pontuações cruas antes do softmax. Útil para entender logprobs e temperatura.

- **Onde estudar:** [M1 · Como LLMs funcionam](../estudo/M01-como-llms-funcionam.md) (essencial)
- **Desbloqueia:** [Temperature](02-como-llms-funcionam.md#temperature), [Logprobs](02-como-llms-funcionam.md#logprobs)

<a id="gradient-descent"></a>
### How Does Gradient Descent Work?

[Ler](https://outcomeschool.com/blog/math-behind-gradient-descent)

Como um modelo ajusta pesos para errar menos. Teoria de fundo para fine-tuning.

- **Onde estudar:** [Especialização: Fundamentos de ML](../caminhos/especializacoes.md#ml)
- **Desbloqueia:** [Fine tuning](11-fine-tuning.md#fine-tuning)

<a id="reinforcement-learning"></a>
### What is Reinforcement Learning?

[Ler](https://outcomeschool.com/blog/reinforcement-learning)

Aprender por recompensa. Base para entender RLHF e modelos de raciocínio.

- **Onde estudar:** [Especialização: Fundamentos de ML](../caminhos/especializacoes.md#ml)
- **Desbloqueia:** [RLHF](11-fine-tuning.md#rlhf)
