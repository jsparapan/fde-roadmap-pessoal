# Especializações

Depois dos módulos de estudo (M0 a M10), escolha uma ou duas especializações para ter profundidade no que clientes pedem muito. Cada uma indica a partir de qual módulo já dá para começar, os temas que só existem nela e os temas dos módulos que vale aprofundar.

[← Plano de estudo](../estudo/README.md)

```mermaid
flowchart LR
  N["Módulos M0 a M10"]
  N --> dados["Dados e retrieval"]
  N --> avaliacao["Avaliação e qualidade"]
  N --> seguranca["Segurança e confiança"]
  N --> infra["Plataforma e inferência"]
  N --> aisdlc["Engenharia agêntica (AI SDLC)"]
  N --> customizacao["Customização de modelos"]
  N --> voz["Agentes de voz"]
  N --> ml["Fundamentos de ML"]
```

<a id="dados"></a>
## Dados e retrieval

Sua vantagem natural como analytics engineer: text-to-SQL, camada semântica, busca híbrida e GraphRAG. Muito pedido em clientes com data warehouse.

**Pode começar depois de:** [M6 · RAG e dados estruturados](../estudo/M06-rag-e-dados.md)

**Aprofundar dos módulos:** [Text-to-SQL](../temas/05-rag.md#text-to-sql), [GraphRAG](../temas/05-rag.md#graphrag), [ColBERT](../temas/05-rag.md#colbert), [Hybrid search](../temas/05-rag.md#hybrid-search), [RAG evaluation](../temas/08-avaliacao-e-observabilidade.md#rag-evaluation), [Agentic RAG](../temas/05-rag.md#agentic-rag)

**Projetos:** [Analista de dados conversacional (text-to-SQL + MCP)](../projetos/02-analista-de-dados-conversacional/README.md), [Assistente de políticas com RAG](../projetos/03-assistente-de-politicas-rag/README.md)

<a id="avaliacao"></a>
## Avaliação e qualidade

Quem domina evals decide quando o agente vai para produção: golden datasets, corretores, drift e modo sombra.

**Pode começar depois de:** [M9 · Produção e system design](../estudo/M09-producao-e-system-design.md)

**Aprofundar dos módulos:** [LLM as judge](../temas/08-avaliacao-e-observabilidade.md#llm-as-judge), [Agent evaluation](../temas/08-avaliacao-e-observabilidade.md#agent-evaluation), [RAG evaluation](../temas/08-avaliacao-e-observabilidade.md#rag-evaluation), [Drift](../temas/08-avaliacao-e-observabilidade.md#drift), [Shadow deployment](../temas/12-system-design-e-infra.md#shadow-deployment), [Verificação do que o agente produz](../temas/15-ai-sdlc.md#sdlc-verificacao)

**Projetos:** [Triagem de mensagens de clientes](../projetos/01-triagem-de-mensagens/README.md), [Agente de análise de reembolso (fluxo completo)](../projetos/04-agente-de-reembolso/README.md)

<a id="seguranca"></a>
## Segurança e confiança

Prompt injection, sandbox, menor privilégio e guardrails. Essencial em bancos, saúde e governo.

**Pode começar depois de:** [M7 · Segurança e confiança](../estudo/M07-seguranca-e-confianca.md)

**Aprofundar dos módulos:** [Prompt injection](../temas/09-seguranca-e-confianca.md#prompt-injection), [Agent security](../temas/09-seguranca-e-confianca.md#agent-security), [Guardrails](../temas/09-seguranca-e-confianca.md#guardrails), [Segurança de agentes de código](../temas/15-ai-sdlc.md#sdlc-seguranca), [Data poisoning](../temas/09-seguranca-e-confianca.md#data-poisoning)

**Projetos:** [Analista de dados conversacional (text-to-SQL + MCP)](../projetos/02-analista-de-dados-conversacional/README.md), [Agente de análise de reembolso (fluxo completo)](../projetos/04-agente-de-reembolso/README.md)

<a id="infra"></a>
## Plataforma e inferência

Para clientes que hospedam modelos ou têm restrição de dados: serving, GPU e otimização de inferência.

**Pode começar depois de:** [M9 · Produção e system design](../estudo/M09-producao-e-system-design.md)

**Temas desta especialização:**

- [ ] [Paged attention](../temas/10-latencia-e-custo.md#paged-attention): Gerenciar o KV cache em páginas. Ideia central do vLLM.
- [ ] [Continuous batching](../temas/10-latencia-e-custo.md#continuous-batching): Atender vários pedidos ao mesmo tempo sem esperar o lote fechar. Throughput em servidores próprios.
- [ ] [Speculative decoding](../temas/10-latencia-e-custo.md#speculative-decoding): Um modelo pequeno chuta e o grande confirma. Ganha velocidade sem perder qualidade.
- [ ] [PD disaggregation](../temas/10-latencia-e-custo.md#pd-disaggregation): Separar as duas fases em máquinas diferentes. Tema de infra avançada.
- [ ] [GGUF](../temas/10-latencia-e-custo.md#gguf): Formato de modelo quantizado para rodar localmente. Você usou na trilha de fine-tuning.
- [ ] [llama.cpp](../temas/10-latencia-e-custo.md#llama-cpp): Rodar modelos em CPU e máquinas comuns. Útil para demos on-premises.
- [ ] [SGLang](../temas/10-latencia-e-custo.md#sglang): Outro motor de serving, forte em saídas estruturadas.
- [ ] [TensorRT LLM](../temas/10-latencia-e-custo.md#tensorrt-llm): Motor da NVIDIA para máximo desempenho em GPUs dela.
- [ ] [GPU](../temas/12-system-design-e-infra.md#gpu): Por que GPU é o hardware de IA.
- [ ] [CUDA](../temas/12-system-design-e-infra.md#cuda): O código que roda na GPU. Nível de infra profunda.
- [ ] [TPU](../temas/12-system-design-e-infra.md#tpu): O acelerador do Google. Relevante em clientes GCP.
- [ ] [LPU](../temas/12-system-design-e-infra.md#lpu): Hardware focado em inferência rápida.
- [ ] [NPU](../temas/12-system-design-e-infra.md#npu): Aceleradores em dispositivos. Para casos on-device.

**Aprofundar dos módulos:** [vLLM](../temas/10-latencia-e-custo.md#vllm), [GPU memory](../temas/10-latencia-e-custo.md#gpu-memory), [KV cache](../temas/10-latencia-e-custo.md#kv-cache), [LLM gateway](../temas/12-system-design-e-infra.md#llm-gateway)

**Projetos:** [Produção e operação da plataforma Aurora](../projetos/05-producao-e-operacao/README.md), [Especialização: destilar a triagem num modelo pequeno](../projetos/07-especializacao-destilacao/README.md)

<a id="aisdlc"></a>
## Engenharia agêntica (AI SDLC)

Ajudar clientes a transformar o próprio desenvolvimento com agentes: software factories, DevEx, medição de impacto e adoção. Quem gosta de resolver problemas tende a virar FDE interno nessa frente.

**Pode começar depois de:** [M4 · Construir com agentes de código (AI SDLC)](../estudo/M04-construir-com-agentes-de-codigo.md)

**Temas desta especialização:**

- [ ] [Software factories](../temas/15-ai-sdlc.md#sdlc-fabrica): Pipelines em que agentes planejam, constroem, revisam e entregam software de forma contínua, com um ciclo externo que mede e melhora a própria fábrica. Para o FDE: É para onde muitos clientes estão indo; a plataforma compartilhada do Passo 04 é parente direta disso.
- [ ] [Medir o impacto real da IA](../temas/15-ai-sdlc.md#sdlc-medicao): DORA, métricas de produtividade como insumo ligado a valor de negócio, lei de Goodhart e a constatação de que mais agentes não aceleram a entrega por si só. Para o FDE: Ligado à linha de base do Passo 02 e às métricas do Passo 13: o cliente vai perguntar "quanto melhorou?".
- [ ] [Developer experience, plataformas e portais](../temas/15-ai-sdlc.md#sdlc-devex): DevEx como fundação: quem investiu nela colhe mais com agentes. Portais de desenvolvedor com caminhos padrão para soluções agênticas, inclusive para citizen developers. Para o FDE: Explica por que alguns clientes avançam rápido e outros travam; entra na prontidão do Passo 01.
- [ ] [Pessoas, papéis e adoção](../temas/15-ai-sdlc.md#sdlc-pessoas): Remuneração por habilidades de IA, motivação, novos papéis (inclusive FDE interno), lei de Conway e efeitos sobre open source. Para o FDE: Gestão da mudança do Passo 12 e o seu próprio posicionamento de carreira.

**Aprofundar dos módulos:** [Revisão de código na era agêntica](../temas/15-ai-sdlc.md#sdlc-revisao), [Qualidade embutida no harness](../temas/15-ai-sdlc.md#sdlc-harness-qualidade), [Spec-driven development e planos](../temas/15-ai-sdlc.md#sdlc-sdd)

**Projetos:** [Sua bancada de engenharia agêntica](../projetos/00-bancada-de-engenharia-agentica/README.md), [Produção e operação da plataforma Aurora](../projetos/05-producao-e-operacao/README.md)

<a id="customizacao"></a>
## Customização de modelos

Fine-tuning, LoRA e destilação para cortar custo em alto volume ou fixar comportamento. Saber quando NÃO treinar é metade do valor.

**Pode começar depois de:** [M8 · Modelos, latência e custo](../estudo/M08-modelos-latencia-e-custo.md)

**Temas desta especialização:**

- [ ] [Fine tuning](../temas/11-fine-tuning.md#fine-tuning): Continuar o treino com dados do cliente para ajustar comportamento ou formato.
- [ ] [Instruction tuning](../temas/11-fine-tuning.md#instruction-tuning): Treinar o modelo para seguir instruções. Explica por que modelos de chat se comportam como se comportam.
- [ ] [LoRA](../temas/11-fine-tuning.md#lora): Treinar só pequenas matrizes extras. Fine-tuning barato.
- [ ] [QLoRA](../temas/11-fine-tuning.md#qlora): LoRA sobre modelo quantizado. Cabe numa GPU só.
- [ ] [Prefix tuning](../temas/11-fine-tuning.md#prefix-tuning): Outra forma leve de adaptação. Saiba que existe.
- [ ] [Distillation](../temas/11-fine-tuning.md#distillation): Um modelo grande ensina um pequeno. Caminho para cortar custo em tarefas de alto volume.
- [ ] [Continual learning](../temas/11-fine-tuning.md#continual-learning): Aprender coisas novas sem esquecer as antigas.
- [ ] [RLHF](../temas/11-fine-tuning.md#rlhf): Ajustar o modelo com preferência humana. Contexto de como os modelos são treinados.
- [ ] [DPO](../temas/11-fine-tuning.md#dpo): Alternativa mais simples ao RLHF.

**Aprofundar dos módulos:** [RAG vs fine-tuning](../temas/11-fine-tuning.md#rag-vs-ft), [Synthetic data](../temas/11-fine-tuning.md#synthetic-data), [SLM](../temas/03-escolha-de-modelo.md#slm)

**Projetos:** [Especialização: destilar a triagem num modelo pequeno](../projetos/07-especializacao-destilacao/README.md)

<a id="voz"></a>
## Agentes de voz

Suporte, vendas e agendamento por telefone: latência, turnos e telefonia.

**Pode começar depois de:** [M5 · Agentes, ferramentas e MCP](../estudo/M05-agentes-e-ferramentas.md)

**Temas desta especialização:**

- [ ] [Voice design](../temas/13-agente-de-voz.md#voice-design): Visão de ponta a ponta de um agente de voz. Comece por aqui.
- [ ] [Cascata vs S2S](../temas/13-agente-de-voz.md#cascaded-vs-s2s): Fala→texto→LLM→fala vs modelo que fala direto. A primeira decisão de arquitetura.
- [ ] [Duplex](../temas/13-agente-de-voz.md#duplex): Um fala de cada vez vs os dois ao mesmo tempo.
- [ ] [WebRTC WebSocket](../temas/13-agente-de-voz.md#webrtc-websocket): Transporte de áudio: qual usar e por quê.
- [ ] [Turn taking](../temas/13-agente-de-voz.md#turn-taking): Saber quando é a vez de falar.
- [ ] [Endpointing](../temas/13-agente-de-voz.md#endpointing): Detectar o fim da fala do usuário.
- [ ] [Turn detection](../temas/13-agente-de-voz.md#turn-detection): Detectar fim de turno por silêncio vs por modelo.
- [ ] [Dynamic endpointing](../temas/13-agente-de-voz.md#dynamic-endpointing): Ajustar a espera ao ritmo de cada pessoa.
- [ ] [Cutting off](../temas/13-agente-de-voz.md#cutting-off): As causas de interromper o usuário e como evitar.
- [ ] [Long pauses](../temas/13-agente-de-voz.md#long-pauses): Não atropelar quem está pensando.
- [ ] [Unfinished input](../temas/13-agente-de-voz.md#unfinished-input): Esperar entradas que vêm em partes.
- [ ] [Barge in](../temas/13-agente-de-voz.md#barge-in): O usuário interrompe o agente.
- [ ] [Noise vs interruption](../temas/13-agente-de-voz.md#noise-vs-interruption): Separar interrupção de ruído.
- [ ] [Backchannels](../temas/13-agente-de-voz.md#backchannels): Sinais de escuta que não são interrupção.
- [ ] [Stop speaking](../temas/13-agente-de-voz.md#stop-speaking): Parar o áudio na hora certa.
- [ ] [Truncate context](../temas/13-agente-de-voz.md#truncate-context): O histórico deve ter só o que o usuário ouviu.
- [ ] [False interruption](../temas/13-agente-de-voz.md#false-interruption): Retomar quando a interrupção não era real.
- [ ] [Latency budget](../temas/13-agente-de-voz.md#latency-budget): Dividir o tempo máximo entre cada etapa. Técnica que vale para qualquer agente.
- [ ] [Voice latency](../temas/13-agente-de-voz.md#voice-latency): Como medir a latência percebida.
- [ ] [Time to first audio](../temas/13-agente-de-voz.md#ttfa): O primeiro som importa mais que o tempo total.
- [ ] [Sentence chunking](../temas/13-agente-de-voz.md#sentence-chunking): Mandar frase a frase para a síntese de voz.
- [ ] [Streaming TTS](../temas/13-agente-de-voz.md#streaming-tts): Síntese de voz em streaming.
- [ ] [Speculative generation](../temas/13-agente-de-voz.md#speculative-generation): Começar a pensar a resposta antes do fim da fala.
- [ ] [Filler phrases](../temas/13-agente-de-voz.md#filler-phrases): "Só um instante..." para esconder espera.
- [ ] [Slow tools](../temas/13-agente-de-voz.md#slow-tools): Lidar com ferramentas lentas sem silêncio constrangedor.
- [ ] [Voice prompt](../temas/13-agente-de-voz.md#voice-prompt): Prompt para fala: frases curtas, sem markdown.
- [ ] [Voice function calling](../temas/13-agente-de-voz.md#voice-function-calling): Ferramentas no meio de uma conversa falada.
- [ ] [Structured inputs](../temas/13-agente-de-voz.md#structured-inputs): Datas, números e endereços falados.
- [ ] [Confirm correct](../temas/13-agente-de-voz.md#confirm-correct): Confirmar o que foi entendido.
- [ ] [Conversation state](../temas/13-agente-de-voz.md#conversation-state): Estado ao longo de uma ligação longa.
- [ ] [Voice handoffs](../temas/13-agente-de-voz.md#voice-handoffs): Passar a ligação entre agentes especialistas.
- [ ] [Call ending](../temas/13-agente-de-voz.md#call-ending): Encerrar a ligação na hora certa.
- [ ] [Pronunciation](../temas/13-agente-de-voz.md#pronunciation): Pronunciar nomes e marcas corretamente.
- [ ] [Keyword boosting](../temas/13-agente-de-voz.md#keyword-boosting): Ajudar o reconhecimento de fala com termos do domínio.
- [ ] [Accents noise](../temas/13-agente-de-voz.md#accents-noise): Sotaques e ambientes barulhentos.
- [ ] [Language switching](../temas/13-agente-de-voz.md#language-switching): Trocar de idioma no meio da ligação.
- [ ] [Phone calls](../temas/13-agente-de-voz.md#phone-calls): Ligar o agente à telefonia.
- [ ] [SIP RTP](../temas/13-agente-de-voz.md#sip-rtp): Os protocolos da telefonia.
- [ ] [DTMF](../temas/13-agente-de-voz.md#dtmf): Teclas do telefone como entrada.
- [ ] [AMD](../temas/13-agente-de-voz.md#amd): Detectar caixa postal.
- [ ] [Outbound](../temas/13-agente-de-voz.md#outbound): Agente que faz ligações.
- [ ] [Call transfer](../temas/13-agente-de-voz.md#call-transfer): Transferir para humano levando o contexto. O "escalonamento" da voz.
- [ ] [Voice eval](../temas/13-agente-de-voz.md#voice-eval): Evals para voz.
- [ ] [Simulated callers](../temas/13-agente-de-voz.md#simulated-callers): Testar com ligações simuladas em escala.
- [ ] [Voice metrics](../temas/13-agente-de-voz.md#voice-metrics): Métricas de produção para voz.
- [ ] [Voice debugging](../temas/13-agente-de-voz.md#voice-debugging): Depurar uma ligação ruim com traces e gravações.
- [ ] [Voice guardrails](../temas/13-agente-de-voz.md#voice-guardrails): Guardrails em ligações ao vivo.
- [ ] [Voice scaling](../temas/13-agente-de-voz.md#voice-scaling): Escalar para milhares de ligações.
- [ ] [Voice cost](../temas/13-agente-de-voz.md#voice-cost): O que compõe o custo por minuto.

**Aprofundar dos módulos:** [Function calling](../temas/06-agentes-e-ferramentas.md#function-calling), [Latency budget](../temas/13-agente-de-voz.md#latency-budget)

**Projetos:** [Especialização: agente de voz "Onde está meu pedido?"](../projetos/06-especializacao-agente-de-voz/README.md)

<a id="ml"></a>
## Fundamentos de ML

Base de machine learning clássico para conversar com times de dados e entender fine-tuning por dentro.

**Pode começar depois de:** [M1 · Como LLMs funcionam](../estudo/M01-como-llms-funcionam.md)

**Temas desta especialização:**

- [ ] [Feature engineering](../temas/01-ml-essencial.md#feature-engineering): Transformar dados brutos em sinais úteis. Você já faz isso como analytics engineer; aqui é o mesmo raciocínio aplicado a modelos.
- [ ] [One hot](../temas/01-ml-essencial.md#one-hot): Como categorias viram números. Detalhe técnico útil para entender por que embeddings foram um salto.
- [ ] [Epoch batch](../temas/01-ml-essencial.md#epoch-batch): Vocabulário de treino. Necessário só quando a conversa chega em fine-tuning.
- [ ] [Activation](../temas/01-ml-essencial.md#activation): Sigmoid, ReLU, softmax: as não linearidades. Teoria de fundo; leia por cima.
- [ ] [Gradient descent](../temas/01-ml-essencial.md#gradient-descent): Como um modelo ajusta pesos para errar menos. Teoria de fundo para fine-tuning.
- [ ] [Reinforcement learning](../temas/01-ml-essencial.md#reinforcement-learning): Aprender por recompensa. Base para entender RLHF e modelos de raciocínio.

**Aprofundar dos módulos:** [Machine learning](../temas/01-ml-essencial.md#machine-learning), [Supervisionado](../temas/01-ml-essencial.md#supervisionado), [Neural network](../temas/01-ml-essencial.md#neural-network), [Bias variance](../temas/01-ml-essencial.md#bias-variance)

## Uma sugestão para o seu perfil

Com 3 anos de analytics engineering e 5 de desenvolvimento, **Dados e retrieval** é a especialização onde você já começa na frente: clientes com data warehouse querem agentes que respondam com números certos e auditáveis. **Avaliação e qualidade** combina bem com ela, porque medir é o seu dia a dia. É uma sugestão; a escolha é sua.
