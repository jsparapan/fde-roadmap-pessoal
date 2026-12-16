# Caminhos: pré-requisitos

O que vem antes do quê. Cada seta vai do pré-requisito para o tema que ele desbloqueia. Os diagramas estão divididos por área para caberem na tela; setas que cruzam áreas aparecem na área do tema de destino.

Use assim: antes de estudar um tema, confira se as caixas que apontam para ele já estão firmes. Cada tema em `temas/` também lista seus pré-requisitos e o que desbloqueia.

## Fundamentos e LLM

```mermaid
flowchart LR
  bpe["BPE"]
  confusion_matrix["Confusion matrix"]
  context_window["Context window"]
  cosine["Cosine similarity"]
  embeddings["Embeddings"]
  hallucination["Hallucination"]
  llm["LLM"]
  llm_routing["LLM routing"]
  logits["Logits"]
  logprobs["Logprobs"]
  lost_in_the_middle["Lost in the middle"]
  lrm["LRM"]
  neural_network["Neural network"]
  precision_recall["Precision/recall"]
  self_attention["Self attention"]
  slm["SLM"]
  softmax["Softmax"]
  temperature["Temperature"]
  tokenization["Tokenization"]
  transformer["Transformer"]
  neural_network --> llm
  softmax --> llm
  llm --> tokenization
  tokenization --> bpe
  tokenization --> context_window
  context_window --> lost_in_the_middle
  llm --> hallucination
  softmax --> hallucination
  softmax --> temperature
  logits --> temperature
  logits --> logprobs
  llm --> embeddings
  embeddings --> cosine
  confusion_matrix --> precision_recall
  slm --> llm_routing
  lrm --> llm_routing
  transformer --> self_attention
  neural_network --> transformer
```

## Prompt e contexto

```mermaid
flowchart LR
  context_compaction["Context compaction"]
  context_engineering["Context engineering"]
  context_window["Context window"]
  cot["Chain-of-thought"]
  in_context_learning["In context learning"]
  kv_cache["KV cache"]
  prompt_caching["Prompt caching"]
  prompt_chaining["Prompt chaining"]
  prompt_engineering["Prompt engineering"]
  self_consistency["Self consistency"]
  system_prompt["System prompt"]
  tree_of_thoughts["Tree of thoughts"]
  context_window --> context_engineering
  prompt_engineering --> context_engineering
  context_engineering --> context_compaction
  prompt_engineering --> system_prompt
  prompt_engineering --> in_context_learning
  prompt_engineering --> cot
  cot --> self_consistency
  prompt_engineering --> prompt_chaining
  cot --> tree_of_thoughts
  kv_cache --> prompt_caching
```

## RAG

```mermaid
flowchart LR
  agent_loop["Agent loop"]
  agentic_rag["Agentic RAG"]
  ann["ANN"]
  bm25["BM25"]
  chunking["Chunking"]
  colbert["ColBERT"]
  constrained_decoding["Constrained decoding"]
  contextual_retrieval["Contextual retrieval"]
  cosine["Cosine similarity"]
  embedding_model["Embedding model"]
  embeddings["Embeddings"]
  graphrag["GraphRAG"]
  hnsw["HNSW"]
  hybrid_search["Hybrid search"]
  hyde["HyDE"]
  inverted_index["Inverted index"]
  prompt_engineering["Prompt engineering"]
  query_rewriting["Query rewriting"]
  rag["RAG"]
  reranker["Reranker"]
  semantic_search["Semantic search"]
  sparse_dense["Sparse dense"]
  text_to_sql["Text-to-SQL"]
  vector_db["Vector db"]
  vectorless_rag["Vectorless RAG"]
  cosine --> semantic_search
  embeddings --> embedding_model
  semantic_search --> vector_db
  vector_db --> ann
  ann --> hnsw
  inverted_index --> bm25
  bm25 --> sparse_dense
  embeddings --> sparse_dense
  sparse_dense --> hybrid_search
  semantic_search --> hybrid_search
  hybrid_search --> reranker
  semantic_search --> rag
  prompt_engineering --> rag
  rag --> chunking
  chunking --> contextual_retrieval
  rag --> hyde
  rag --> query_rewriting
  reranker --> colbert
  rag --> agentic_rag
  agent_loop --> agentic_rag
  rag --> graphrag
  rag --> vectorless_rag
  prompt_engineering --> text_to_sql
  constrained_decoding --> text_to_sql
```

## Agentes e engenharia agêntica

```mermaid
flowchart LR
  a2a["A2A"]
  agent_communication["Agent communication"]
  agent_loop["Agent loop"]
  agent_memory["Agent memory"]
  agent_skills["Agent skills"]
  ai_agent["AI agent"]
  browser_agents["Browser agents"]
  computer_use["Computer use"]
  constrained_decoding["Constrained decoding"]
  deep_research["Deep research"]
  function_calling["Function calling"]
  graph_engineering["Graph engineering"]
  harness["Harness"]
  hitl["Human-in-the-loop"]
  langgraph["LangGraph"]
  loop_engineering["Loop engineering"]
  mcp["MCP"]
  mcp_vs_api["MCP vs API"]
  multi_agent["Multi agent"]
  orchestration["Orchestration"]
  plan_execute["Plan execute"]
  prompt_engineering["Prompt engineering"]
  react["ReAct"]
  reflection["Reflection"]
  subagents["Subagents"]
  prompt_engineering --> function_calling
  function_calling --> constrained_decoding
  function_calling --> ai_agent
  ai_agent --> agent_loop
  agent_loop --> react
  agent_loop --> plan_execute
  agent_loop --> reflection
  agent_loop --> hitl
  agent_loop --> agent_memory
  function_calling --> mcp
  mcp --> mcp_vs_api
  mcp --> agent_skills
  react --> multi_agent
  multi_agent --> subagents
  agent_communication --> a2a
  multi_agent --> agent_communication
  multi_agent --> orchestration
  agent_loop --> computer_use
  computer_use --> browser_agents
  subagents --> deep_research
  agent_loop --> harness
  agent_loop --> loop_engineering
  agent_loop --> graph_engineering
  graph_engineering --> langgraph
```

## Avaliação, segurança e operação

```mermaid
flowchart LR
  agent_evaluation["Agent evaluation"]
  agent_loop["Agent loop"]
  agent_security["Agent security"]
  drift["Drift"]
  function_calling["Function calling"]
  guardrails["Guardrails"]
  llm["LLM"]
  llm_as_judge["LLM as judge"]
  llm_evaluation["LLM evaluation"]
  llmops["LLMOps"]
  mcp["MCP"]
  observability["Observability"]
  precision_recall["Precision/recall"]
  prompt_injection["Prompt injection"]
  rag["RAG"]
  rag_evaluation["RAG evaluation"]
  shadow_deployment["Shadow deployment"]
  precision_recall --> llm_evaluation
  llm_evaluation --> llm_as_judge
  llm_evaluation --> rag_evaluation
  rag --> rag_evaluation
  llm_evaluation --> agent_evaluation
  agent_loop --> agent_evaluation
  agent_loop --> observability
  llm_evaluation --> drift
  function_calling --> prompt_injection
  prompt_injection --> agent_security
  mcp --> agent_security
  llm --> guardrails
  agent_evaluation --> shadow_deployment
  observability --> shadow_deployment
  llm_evaluation --> llmops
  observability --> llmops
```

## Inferência e customização

```mermaid
flowchart LR
  autoregressive["Autoregressive"]
  continuous_batching["Continuous batching"]
  distillation["Distillation"]
  dpo["DPO"]
  fine_tuning["Fine tuning"]
  gguf["GGUF"]
  gpu_memory["GPU memory"]
  gradient_descent["Gradient descent"]
  kv_cache["KV cache"]
  llama_cpp["llama.cpp"]
  lora["LoRA"]
  ollama["Ollama"]
  paged_attention["Paged attention"]
  pd_disaggregation["PD disaggregation"]
  prefill_decode["Prefill decode"]
  qlora["QLoRA"]
  quantization["Quantization"]
  rag["RAG"]
  rag_vs_ft["RAG vs fine-tuning"]
  reinforcement_learning["Reinforcement learning"]
  rlhf["RLHF"]
  self_attention["Self attention"]
  slm["SLM"]
  speculative_decoding["Speculative decoding"]
  split["Train/val/test split"]
  vllm["vLLM"]
  self_attention --> kv_cache
  kv_cache --> paged_attention
  kv_cache --> continuous_batching
  paged_attention --> vllm
  continuous_batching --> vllm
  prefill_decode --> speculative_decoding
  autoregressive --> prefill_decode
  prefill_decode --> pd_disaggregation
  quantization --> gguf
  gguf --> llama_cpp
  llama_cpp --> ollama
  kv_cache --> gpu_memory
  fine_tuning --> lora
  lora --> qlora
  quantization --> qlora
  fine_tuning --> distillation
  slm --> distillation
  gradient_descent --> fine_tuning
  split --> fine_tuning
  rag --> rag_vs_ft
  fine_tuning --> rag_vs_ft
  rlhf --> dpo
  reinforcement_learning --> rlhf
```

## Voz

```mermaid
flowchart LR
  agent_evaluation["Agent evaluation"]
  barge_in["Barge in"]
  call_transfer["Call transfer"]
  cascaded_vs_s2s["Cascata vs S2S"]
  endpointing["Endpointing"]
  function_calling["Function calling"]
  hitl["Human-in-the-loop"]
  latency_budget["Latency budget"]
  prefill_decode["Prefill decode"]
  streaming["Streaming"]
  streaming_tts["Streaming TTS"]
  turn_taking["Turn taking"]
  voice_design["Voice design"]
  voice_eval["Voice eval"]
  voice_function_calling["Voice function calling"]
  voice_design --> cascaded_vs_s2s
  voice_design --> latency_budget
  prefill_decode --> latency_budget
  turn_taking --> barge_in
  turn_taking --> endpointing
  streaming --> streaming_tts
  function_calling --> voice_function_calling
  voice_design --> voice_function_calling
  hitl --> call_transfer
  agent_evaluation --> voice_eval
```

## AI SDLC (Build without limits)

```mermaid
flowchart LR
  agent_security["Agent security"]
  agent_skills["Agent skills"]
  claude_code["Claude code"]
  context_engineering["Context engineering"]
  harness["Harness"]
  llm_evaluation["LLM evaluation"]
  mcp["MCP"]
  plan_execute["Plan execute"]
  prompt_caching["Prompt caching"]
  sdlc_conhecimento_codigo["Entender bases de código e legado"]
  sdlc_contexto["Contexto para agentes de código"]
  sdlc_custo["Custo e tokens de agentes de código"]
  sdlc_fabrica["Software factories"]
  sdlc_harness_qualidade["Qualidade embutida no harness"]
  sdlc_medicao["Medir o impacto real da IA"]
  sdlc_paralelismo["Sessões paralelas e controle de versão"]
  sdlc_revisao["Revisão de código na era agêntica"]
  sdlc_sdd["Spec-driven development e planos"]
  sdlc_seguranca["Segurança de agentes de código"]
  sdlc_skills_mods["Skills, mods e plugins"]
  sdlc_verificacao["Verificação do que o agente produz"]
  semantic_search["Semantic search"]
  claude_code --> sdlc_revisao
  llm_evaluation --> sdlc_verificacao
  harness --> sdlc_harness_qualidade
  sdlc_verificacao --> sdlc_harness_qualidade
  context_engineering --> sdlc_contexto
  mcp --> sdlc_conhecimento_codigo
  semantic_search --> sdlc_conhecimento_codigo
  sdlc_harness_qualidade --> sdlc_fabrica
  sdlc_revisao --> sdlc_fabrica
  llm_evaluation --> sdlc_medicao
  agent_security --> sdlc_seguranca
  prompt_caching --> sdlc_custo
  agent_skills --> sdlc_skills_mods
  plan_execute --> sdlc_sdd
  claude_code --> sdlc_paralelismo
```

## Ordem macro sugerida para você

Você já estudou boa parte da teoria. A ordem abaixo prioriza o que falta para **conduzir** um projeto, intercalando com os projetos:

0. Step 15 (AI SDLC): qualidade no harness, verificação e revisão → montar a **P0** (bancada), que você usa em todos os outros projetos.
1. Revisão rápida dos steps 0, 2 e 4 (os marcados `visto`) → começar o **P1**.
2. Step 8 (avaliação) a fundo, junto com o P1: é a maior lacuna de quem só estudou.
3. Step 6 (agentes, MCP) + text-to-SQL → **P2**.
4. Step 5 (RAG avançado) → **P3**.
5. Step 9 (segurança) + releitura dos 13 passos → **P4**.
6. Steps 10 e 12 → **P5**.
7. Especialização (veja [especializacoes.md](especializacoes.md)).
