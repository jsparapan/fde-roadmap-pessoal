# Progresso

Marque conforme avança. Para a trilha de estudo, um tema está "feito" quando você consegue responder: *se um cliente me perguntasse isso amanhã, eu conseguiria explicar e tomar uma decisão?*

## Projetos

- [ ] P0 · Sua bancada de engenharia agêntica
- [ ] P1 · Triagem de mensagens de clientes
- [ ] P2 · Analista de dados conversacional (text-to-SQL + MCP)
- [ ] P3 · Assistente de políticas com RAG
- [ ] P4 · Agente de análise de reembolso (fluxo completo)
- [ ] P5 · Produção e operação da plataforma Aurora
- [ ] P6 · Especialização: agente de voz "Onde está meu pedido?"
- [ ] P7 · Especialização: destilar a triagem num modelo pequeno

## Passos do fluxo (autoavaliação completa)

- [ ] [01 · Priorizar o caso de uso](fluxo/01-priorizar.md)
- [ ] [02 · Descobrir o caso de uso](fluxo/02-descobrir.md)
- [ ] [03 · Desenhar a arquitetura do agente](fluxo/03-arquitetura-do-agente.md)
- [ ] [04 · Desenhar a plataforma do agente](fluxo/04-plataforma.md)
- [ ] [05 · Desenhar os critérios de aceite](fluxo/05-criterios-de-aceite.md)
- [ ] [06 · Construir o protótipo](fluxo/06-prototipo.md)
- [ ] [07 · Criar os evals](fluxo/07-evals.md)
- [ ] [08 · Hillclimbing nos evals](fluxo/08-hillclimbing.md)
- [ ] [09 · Montar o ambiente de produção](fluxo/09-ambiente-de-producao.md)
- [ ] [10 · Rodar em modo sombra](fluxo/10-modo-sombra.md)
- [ ] [11 · Fechar a aprovação de go-live](fluxo/11-go-live.md)
- [ ] [12 · Planejar o rollout](fluxo/12-rollout.md)
- [ ] [13 · Manter o agente](fluxo/13-manter.md)

## Temas por step

<details><summary>Step 0 · Essenciais: as seis palavras (1)</summary>

- [ ] ✅ [As seis palavras](temas/00-essenciais.md#seis-palavras)

</details>

<details><summary>Step 1 · IA e Machine Learning essenciais (15)</summary>

- [ ] [Machine learning](temas/01-ml-essencial.md#machine-learning)
- [ ] [Supervisionado](temas/01-ml-essencial.md#supervisionado)
- [ ] [Feature engineering](temas/01-ml-essencial.md#feature-engineering)
- [ ] [One hot](temas/01-ml-essencial.md#one-hot)
- [ ] [Train/val/test split](temas/01-ml-essencial.md#split)
- [ ] [Bias variance](temas/01-ml-essencial.md#bias-variance)
- [ ] [Epoch batch](temas/01-ml-essencial.md#epoch-batch)
- [ ] [Confusion matrix](temas/01-ml-essencial.md#confusion-matrix)
- [ ] [Precision/recall](temas/01-ml-essencial.md#precision-recall)
- [ ] [Neural network](temas/01-ml-essencial.md#neural-network)
- [ ] [Activation](temas/01-ml-essencial.md#activation)
- [ ] [Softmax](temas/01-ml-essencial.md#softmax)
- [ ] [Logits](temas/01-ml-essencial.md#logits)
- [ ] [Gradient descent](temas/01-ml-essencial.md#gradient-descent)
- [ ] [Reinforcement learning](temas/01-ml-essencial.md#reinforcement-learning)

</details>

<details><summary>Step 2 · Como LLMs funcionam (20)</summary>

- [ ] ✅ [Generative AI](temas/02-como-llms-funcionam.md#generative-ai)
- [ ] ✅ [LLM](temas/02-como-llms-funcionam.md#llm)
- [ ] [Autoregressive](temas/02-como-llms-funcionam.md#autoregressive)
- [ ] [Pretraining](temas/02-como-llms-funcionam.md#pretraining)
- [ ] ✅ [Tokenization](temas/02-como-llms-funcionam.md#tokenization)
- [ ] [BPE](temas/02-como-llms-funcionam.md#bpe)
- [ ] ✅ [Embeddings](temas/02-como-llms-funcionam.md#embeddings)
- [ ] ✅ [Cosine similarity](temas/02-como-llms-funcionam.md#cosine)
- [ ] [Transformer](temas/02-como-llms-funcionam.md#transformer)
- [ ] [Self attention](temas/02-como-llms-funcionam.md#self-attention)
- [ ] [Evolucao arquitetura](temas/02-como-llms-funcionam.md#evolucao-arquitetura)
- [ ] [Greedy beam](temas/02-como-llms-funcionam.md#greedy-beam)
- [ ] ✅ [Temperature](temas/02-como-llms-funcionam.md#temperature)
- [ ] [Top k top p](temas/02-como-llms-funcionam.md#top-k-top-p)
- [ ] [Stop tokens](temas/02-como-llms-funcionam.md#stop-tokens)
- [ ] [Logprobs](temas/02-como-llms-funcionam.md#logprobs)
- [ ] [Streaming](temas/02-como-llms-funcionam.md#streaming)
- [ ] ✅ [Context window](temas/02-como-llms-funcionam.md#context-window)
- [ ] [Lost in the middle](temas/02-como-llms-funcionam.md#lost-in-the-middle)
- [ ] ✅ [Hallucination](temas/02-como-llms-funcionam.md#hallucination)

</details>

<details><summary>Step 3 · Escolhendo o modelo para o cliente (8)</summary>

- [ ] [SLM](temas/03-escolha-de-modelo.md#slm)
- [ ] [LRM](temas/03-escolha-de-modelo.md#lrm)
- [ ] [Test time compute](temas/03-escolha-de-modelo.md#test-time-compute)
- [ ] [MoE](temas/03-escolha-de-modelo.md#moe)
- [ ] ✅ [Multimodal](temas/03-escolha-de-modelo.md#multimodal)
- [ ] [CLIP](temas/03-escolha-de-modelo.md#clip)
- [ ] ✅ [VLM](temas/03-escolha-de-modelo.md#vlm)
- [ ] ✅ [LLM routing](temas/03-escolha-de-modelo.md#llm-routing)

</details>

<details><summary>Step 4 · Prompt engineering e context engineering (10)</summary>

- [ ] ✅ [Prompt engineering](temas/04-prompt-e-contexto.md#prompt-engineering)
- [ ] ✅ [System prompt](temas/04-prompt-e-contexto.md#system-prompt)
- [ ] [In context learning](temas/04-prompt-e-contexto.md#in-context-learning)
- [ ] [Chain-of-thought](temas/04-prompt-e-contexto.md#cot)
- [ ] [Self consistency](temas/04-prompt-e-contexto.md#self-consistency)
- [ ] [Prompt chaining](temas/04-prompt-e-contexto.md#prompt-chaining)
- [ ] [Tree of thoughts](temas/04-prompt-e-contexto.md#tree-of-thoughts)
- [ ] ✅ [Context engineering](temas/04-prompt-e-contexto.md#context-engineering)
- [ ] [Context compaction](temas/04-prompt-e-contexto.md#context-compaction)
- [ ] [Prompt caching](temas/04-prompt-e-contexto.md#prompt-caching)

</details>

<details><summary>Step 5 · RAG sobre os dados do cliente (24)</summary>

- [ ] ✅ [RAG](temas/05-rag.md#rag)
- [ ] ✅ [Embedding model](temas/05-rag.md#embedding-model)
- [ ] ✅ [Vector db](temas/05-rag.md#vector-db)
- [ ] [ANN](temas/05-rag.md#ann)
- [ ] [HNSW](temas/05-rag.md#hnsw)
- [ ] ✅ [Semantic search](temas/05-rag.md#semantic-search)
- [ ] [Inverted index](temas/05-rag.md#inverted-index)
- [ ] ✅ [BM25](temas/05-rag.md#bm25)
- [ ] ✅ [Sparse dense](temas/05-rag.md#sparse-dense)
- [ ] ✅ [Hybrid search](temas/05-rag.md#hybrid-search)
- [ ] ✅ [Reranker](temas/05-rag.md#reranker)
- [ ] ✅ [OCR](temas/05-rag.md#ocr)
- [ ] ✅ [Chunking](temas/05-rag.md#chunking)
- [ ] [Contextual retrieval](temas/05-rag.md#contextual-retrieval)
- [ ] [HyDE](temas/05-rag.md#hyde)
- [ ] [Query rewriting](temas/05-rag.md#query-rewriting)
- [ ] [ColBERT](temas/05-rag.md#colbert)
- [ ] [Image embeddings](temas/05-rag.md#image-embeddings)
- [ ] [Embedding cache](temas/05-rag.md#embedding-cache)
- [ ] [Semantic cache](temas/05-rag.md#semantic-cache)
- [ ] ✅ [Agentic RAG](temas/05-rag.md#agentic-rag)
- [ ] ✅ [GraphRAG](temas/05-rag.md#graphrag)
- [ ] [Vectorless RAG](temas/05-rag.md#vectorless-rag)
- [ ] [Text-to-SQL](temas/05-rag.md#text-to-sql)

</details>

<details><summary>Step 6 · Agentes e integração de ferramentas (25)</summary>

- [ ] ✅ [AI agent](temas/06-agentes-e-ferramentas.md#ai-agent)
- [ ] ✅ [Agentic vs generative](temas/06-agentes-e-ferramentas.md#agentic-vs-generative)
- [ ] ✅ [LLM vs agent](temas/06-agentes-e-ferramentas.md#llm-vs-agent)
- [ ] [Agent vs chatbot](temas/06-agentes-e-ferramentas.md#agent-vs-chatbot)
- [ ] ✅ [Function calling](temas/06-agentes-e-ferramentas.md#function-calling)
- [ ] [Constrained decoding](temas/06-agentes-e-ferramentas.md#constrained-decoding)
- [ ] ✅ [Agent loop](temas/06-agentes-e-ferramentas.md#agent-loop)
- [ ] ✅ [ReAct](temas/06-agentes-e-ferramentas.md#react)
- [ ] [Plan execute](temas/06-agentes-e-ferramentas.md#plan-execute)
- [ ] [Reflection](temas/06-agentes-e-ferramentas.md#reflection)
- [ ] ✅ [Human-in-the-loop](temas/06-agentes-e-ferramentas.md#hitl)
- [ ] ✅ [Agent memory](temas/06-agentes-e-ferramentas.md#agent-memory)
- [ ] [Chatgpt memory](temas/06-agentes-e-ferramentas.md#chatgpt-memory)
- [ ] ✅ [MCP](temas/06-agentes-e-ferramentas.md#mcp)
- [ ] [MCP vs API](temas/06-agentes-e-ferramentas.md#mcp-vs-api)
- [ ] ✅ [Agent skills](temas/06-agentes-e-ferramentas.md#agent-skills)
- [ ] [OKF](temas/06-agentes-e-ferramentas.md#okf)
- [ ] ✅ [Multi agent](temas/06-agentes-e-ferramentas.md#multi-agent)
- [ ] ✅ [Subagents](temas/06-agentes-e-ferramentas.md#subagents)
- [ ] [Agent communication](temas/06-agentes-e-ferramentas.md#agent-communication)
- [ ] [A2A](temas/06-agentes-e-ferramentas.md#a2a)
- [ ] ✅ [Orchestration](temas/06-agentes-e-ferramentas.md#orchestration)
- [ ] [Computer use](temas/06-agentes-e-ferramentas.md#computer-use)
- [ ] [Browser agents](temas/06-agentes-e-ferramentas.md#browser-agents)
- [ ] ✅ [Deep research](temas/06-agentes-e-ferramentas.md#deep-research)

</details>

<details><summary>Step 7 · Engenharia agêntica e agentes de código (7)</summary>

- [ ] [Harness](temas/07-engenharia-agentica.md#harness)
- [ ] [Loop engineering](temas/07-engenharia-agentica.md#loop-engineering)
- [ ] ✅ [Graph engineering](temas/07-engenharia-agentica.md#graph-engineering)
- [ ] ✅ [LangChain](temas/07-engenharia-agentica.md#langchain)
- [ ] ✅ [LangGraph](temas/07-engenharia-agentica.md#langgraph)
- [ ] [Claude code](temas/07-engenharia-agentica.md#claude-code)
- [ ] [Cursor](temas/07-engenharia-agentica.md#cursor)

</details>

<details><summary>Step 8 · Avaliação e observabilidade (6)</summary>

- [ ] ✅ [LLM evaluation](temas/08-avaliacao-e-observabilidade.md#llm-evaluation)
- [ ] ✅ [LLM as judge](temas/08-avaliacao-e-observabilidade.md#llm-as-judge)
- [ ] ✅ [RAG evaluation](temas/08-avaliacao-e-observabilidade.md#rag-evaluation)
- [ ] [Agent evaluation](temas/08-avaliacao-e-observabilidade.md#agent-evaluation)
- [ ] ✅ [Observability](temas/08-avaliacao-e-observabilidade.md#observability)
- [ ] [Drift](temas/08-avaliacao-e-observabilidade.md#drift)

</details>

<details><summary>Step 9 · Segurança e confiança (6)</summary>

- [ ] ✅ [Guardrails](temas/09-seguranca-e-confianca.md#guardrails)
- [ ] [Prompt injection](temas/09-seguranca-e-confianca.md#prompt-injection)
- [ ] [Jailbreaking](temas/09-seguranca-e-confianca.md#jailbreaking)
- [ ] [Agent security](temas/09-seguranca-e-confianca.md#agent-security)
- [ ] [Data poisoning](temas/09-seguranca-e-confianca.md#data-poisoning)
- [ ] [Watermarking](temas/09-seguranca-e-confianca.md#watermarking)

</details>

<details><summary>Step 10 · Latência e custo em produção (15)</summary>

- [ ] [Inference optimization](temas/10-latencia-e-custo.md#inference-optimization)
- [ ] [Prefill decode](temas/10-latencia-e-custo.md#prefill-decode)
- [ ] ✅ [GPU memory](temas/10-latencia-e-custo.md#gpu-memory)
- [ ] [KV cache](temas/10-latencia-e-custo.md#kv-cache)
- [ ] [Paged attention](temas/10-latencia-e-custo.md#paged-attention)
- [ ] [Continuous batching](temas/10-latencia-e-custo.md#continuous-batching)
- [ ] [Speculative decoding](temas/10-latencia-e-custo.md#speculative-decoding)
- [ ] [PD disaggregation](temas/10-latencia-e-custo.md#pd-disaggregation)
- [ ] ✅ [Quantization](temas/10-latencia-e-custo.md#quantization)
- [ ] ✅ [GGUF](temas/10-latencia-e-custo.md#gguf)
- [ ] ✅ [llama.cpp](temas/10-latencia-e-custo.md#llama-cpp)
- [ ] ✅ [Ollama](temas/10-latencia-e-custo.md#ollama)
- [ ] ✅ [vLLM](temas/10-latencia-e-custo.md#vllm)
- [ ] [SGLang](temas/10-latencia-e-custo.md#sglang)
- [ ] [TensorRT LLM](temas/10-latencia-e-custo.md#tensorrt-llm)

</details>

<details><summary>Step 11 · Fine-tuning e customização de modelos (11)</summary>

- [ ] ✅ [Fine tuning](temas/11-fine-tuning.md#fine-tuning)
- [ ] ✅ [RAG vs fine-tuning](temas/11-fine-tuning.md#rag-vs-ft)
- [ ] [Instruction tuning](temas/11-fine-tuning.md#instruction-tuning)
- [ ] ✅ [LoRA](temas/11-fine-tuning.md#lora)
- [ ] ✅ [QLoRA](temas/11-fine-tuning.md#qlora)
- [ ] [Prefix tuning](temas/11-fine-tuning.md#prefix-tuning)
- [ ] [Distillation](temas/11-fine-tuning.md#distillation)
- [ ] ✅ [Synthetic data](temas/11-fine-tuning.md#synthetic-data)
- [ ] [Continual learning](temas/11-fine-tuning.md#continual-learning)
- [ ] [RLHF](temas/11-fine-tuning.md#rlhf)
- [ ] [DPO](temas/11-fine-tuning.md#dpo)

</details>

<details><summary>Step 12 · System design e infraestrutura (11)</summary>

- [ ] [AI system design](temas/12-system-design-e-infra.md#ai-system-design)
- [ ] ✅ [Model serving](temas/12-system-design-e-infra.md#model-serving)
- [ ] [LLM gateway](temas/12-system-design-e-infra.md#llm-gateway)
- [ ] [GPU](temas/12-system-design-e-infra.md#gpu)
- [ ] [CUDA](temas/12-system-design-e-infra.md#cuda)
- [ ] [TPU](temas/12-system-design-e-infra.md#tpu)
- [ ] [LPU](temas/12-system-design-e-infra.md#lpu)
- [ ] [NPU](temas/12-system-design-e-infra.md#npu)
- [ ] [Cloud vs device](temas/12-system-design-e-infra.md#cloud-vs-device)
- [ ] [Shadow deployment](temas/12-system-design-e-infra.md#shadow-deployment)
- [ ] [LLMOps](temas/12-system-design-e-infra.md#llmops)

</details>

<details><summary>Step 13 · Caso real: agente de voz em tempo real (49)</summary>

- [ ] [Voice design](temas/13-agente-de-voz.md#voice-design)
- [ ] [Cascata vs S2S](temas/13-agente-de-voz.md#cascaded-vs-s2s)
- [ ] [Duplex](temas/13-agente-de-voz.md#duplex)
- [ ] [WebRTC WebSocket](temas/13-agente-de-voz.md#webrtc-websocket)
- [ ] [Turn taking](temas/13-agente-de-voz.md#turn-taking)
- [ ] [Endpointing](temas/13-agente-de-voz.md#endpointing)
- [ ] [Turn detection](temas/13-agente-de-voz.md#turn-detection)
- [ ] [Dynamic endpointing](temas/13-agente-de-voz.md#dynamic-endpointing)
- [ ] [Cutting off](temas/13-agente-de-voz.md#cutting-off)
- [ ] [Long pauses](temas/13-agente-de-voz.md#long-pauses)
- [ ] [Unfinished input](temas/13-agente-de-voz.md#unfinished-input)
- [ ] [Barge in](temas/13-agente-de-voz.md#barge-in)
- [ ] [Noise vs interruption](temas/13-agente-de-voz.md#noise-vs-interruption)
- [ ] [Backchannels](temas/13-agente-de-voz.md#backchannels)
- [ ] [Stop speaking](temas/13-agente-de-voz.md#stop-speaking)
- [ ] [Truncate context](temas/13-agente-de-voz.md#truncate-context)
- [ ] [False interruption](temas/13-agente-de-voz.md#false-interruption)
- [ ] [Latency budget](temas/13-agente-de-voz.md#latency-budget)
- [ ] [Voice latency](temas/13-agente-de-voz.md#voice-latency)
- [ ] [Time to first audio](temas/13-agente-de-voz.md#ttfa)
- [ ] [Sentence chunking](temas/13-agente-de-voz.md#sentence-chunking)
- [ ] [Streaming TTS](temas/13-agente-de-voz.md#streaming-tts)
- [ ] [Speculative generation](temas/13-agente-de-voz.md#speculative-generation)
- [ ] [Filler phrases](temas/13-agente-de-voz.md#filler-phrases)
- [ ] [Slow tools](temas/13-agente-de-voz.md#slow-tools)
- [ ] [Voice prompt](temas/13-agente-de-voz.md#voice-prompt)
- [ ] [Voice function calling](temas/13-agente-de-voz.md#voice-function-calling)
- [ ] [Structured inputs](temas/13-agente-de-voz.md#structured-inputs)
- [ ] [Confirm correct](temas/13-agente-de-voz.md#confirm-correct)
- [ ] [Conversation state](temas/13-agente-de-voz.md#conversation-state)
- [ ] [Voice handoffs](temas/13-agente-de-voz.md#voice-handoffs)
- [ ] [Call ending](temas/13-agente-de-voz.md#call-ending)
- [ ] [Pronunciation](temas/13-agente-de-voz.md#pronunciation)
- [ ] [Keyword boosting](temas/13-agente-de-voz.md#keyword-boosting)
- [ ] [Accents noise](temas/13-agente-de-voz.md#accents-noise)
- [ ] [Language switching](temas/13-agente-de-voz.md#language-switching)
- [ ] [Phone calls](temas/13-agente-de-voz.md#phone-calls)
- [ ] [SIP RTP](temas/13-agente-de-voz.md#sip-rtp)
- [ ] [DTMF](temas/13-agente-de-voz.md#dtmf)
- [ ] [AMD](temas/13-agente-de-voz.md#amd)
- [ ] [Outbound](temas/13-agente-de-voz.md#outbound)
- [ ] [Call transfer](temas/13-agente-de-voz.md#call-transfer)
- [ ] [Voice eval](temas/13-agente-de-voz.md#voice-eval)
- [ ] [Simulated callers](temas/13-agente-de-voz.md#simulated-callers)
- [ ] [Voice metrics](temas/13-agente-de-voz.md#voice-metrics)
- [ ] [Voice debugging](temas/13-agente-de-voz.md#voice-debugging)
- [ ] [Voice guardrails](temas/13-agente-de-voz.md#voice-guardrails)
- [ ] [Voice scaling](temas/13-agente-de-voz.md#voice-scaling)
- [ ] [Voice cost](temas/13-agente-de-voz.md#voice-cost)

</details>

<details><summary>Step 14 · Preparação para entrevistas de FDE (3)</summary>

- [ ] [Int coding](temas/14-entrevistas.md#int-coding)
- [ ] [Int system design](temas/14-entrevistas.md#int-system-design)
- [ ] [Int customer](temas/14-entrevistas.md#int-customer)

</details>

<details><summary>Step 15 · AI SDLC: construir com agentes (Build without limits) (14)</summary>

- [ ] [Revisão de código na era agêntica](temas/15-ai-sdlc.md#sdlc-revisao)
- [ ] [Verificação do que o agente produz](temas/15-ai-sdlc.md#sdlc-verificacao)
- [ ] [Qualidade embutida no harness](temas/15-ai-sdlc.md#sdlc-harness-qualidade)
- [ ] [Contexto para agentes de código](temas/15-ai-sdlc.md#sdlc-contexto)
- [ ] [Entender bases de código e legado](temas/15-ai-sdlc.md#sdlc-conhecimento-codigo)
- [ ] [Software factories](temas/15-ai-sdlc.md#sdlc-fabrica)
- [ ] [Medir o impacto real da IA](temas/15-ai-sdlc.md#sdlc-medicao)
- [ ] [Developer experience, plataformas e portais](temas/15-ai-sdlc.md#sdlc-devex)
- [ ] [Segurança de agentes de código](temas/15-ai-sdlc.md#sdlc-seguranca)
- [ ] [Custo e tokens de agentes de código](temas/15-ai-sdlc.md#sdlc-custo)
- [ ] [Skills, mods e plugins](temas/15-ai-sdlc.md#sdlc-skills-mods)
- [ ] [Spec-driven development e planos](temas/15-ai-sdlc.md#sdlc-sdd)
- [ ] [Sessões paralelas e controle de versão](temas/15-ai-sdlc.md#sdlc-paralelismo)
- [ ] [Pessoas, papéis e adoção](temas/15-ai-sdlc.md#sdlc-pessoas)

</details>
