# Step 13 · Caso real: agente de voz em tempo real

**Por que importa para o FDE:** Um dos pedidos mais comuns (suporte, vendas, agendamento) e junta modelos, agentes, ferramentas, latência e system design.

[← Todos os temas](README.md) · [Fluxo de trabalho](../fluxo/README.md)

<a id="voice-design"></a>
### Design a Real-Time Voice AI Agent

[Ler](https://outcomeschool.com/blog/design-a-real-time-voice-ai-agent)

Visão de ponta a ponta de um agente de voz. Comece por aqui.

- **Desbloqueia:** [Cascata vs S2S](13-agente-de-voz.md#cascaded-vs-s2s), [Latency budget](13-agente-de-voz.md#latency-budget), [Voice function calling](13-agente-de-voz.md#voice-function-calling)
- **Pratique em:** [Especialização: agente de voz "Onde está meu pedido?"](../projetos/06-especializacao-agente-de-voz/README.md)

<a id="cascaded-vs-s2s"></a>
### Cascaded vs Speech-to-Speech

[Ler](https://outcomeschool.com/blog/cascaded-vs-speech-to-speech)

Fala→texto→LLM→fala vs modelo que fala direto. A primeira decisão de arquitetura.

- **Pré-requisitos:** [Voice design](13-agente-de-voz.md#voice-design)
- **Pratique em:** [Especialização: agente de voz "Onde está meu pedido?"](../projetos/06-especializacao-agente-de-voz/README.md)

<a id="duplex"></a>
### How do half-duplex and full-duplex voice agents differ?

[Ler](https://outcomeschool.com/blog/half-duplex-vs-full-duplex-voice-agents)

Um fala de cada vez vs os dois ao mesmo tempo.


<a id="webrtc-websocket"></a>
### How do WebRTC and WebSocket differ for voice AI agents?

[Ler](https://outcomeschool.com/blog/webrtc-vs-websocket-for-voice-ai)

Transporte de áudio: qual usar e por quê.


<a id="turn-taking"></a>
### What is turn-taking in a voice AI agent?

[Ler](https://outcomeschool.com/blog/what-is-turn-taking-in-a-voice-ai-agent)

Saber quando é a vez de falar.

- **Desbloqueia:** [Barge in](13-agente-de-voz.md#barge-in), [Endpointing](13-agente-de-voz.md#endpointing)

<a id="endpointing"></a>
### How does endpointing decide when the user has finished speaking?

[Ler](https://outcomeschool.com/blog/endpointing-in-voice-agents)

Detectar o fim da fala do usuário.

- **Pré-requisitos:** [Turn taking](13-agente-de-voz.md#turn-taking)
- **Pratique em:** [Especialização: agente de voz "Onde está meu pedido?"](../projetos/06-especializacao-agente-de-voz/README.md)

<a id="turn-detection"></a>
### How do silence-based and model-based turn detection differ?

[Ler](https://outcomeschool.com/blog/silence-vs-model-based-turn-detection)

Detectar fim de turno por silêncio vs por modelo.


<a id="dynamic-endpointing"></a>
### How does dynamic endpointing adapt to how fast a user talks?

[Ler](https://outcomeschool.com/blog/dynamic-endpointing)

Ajustar a espera ao ritmo de cada pessoa.


<a id="cutting-off"></a>
### Why does a voice agent cut people off mid-sentence?

[Ler](https://outcomeschool.com/blog/voice-agents-cutting-users-off)

As causas de interromper o usuário e como evitar.


<a id="long-pauses"></a>
### How does a voice agent handle long pauses when the user is thinking?

[Ler](https://outcomeschool.com/blog/long-pauses-in-voice-agents)

Não atropelar quem está pensando.


<a id="unfinished-input"></a>
### How does a voice agent know a phone number or email is not finished yet?

[Ler](https://outcomeschool.com/blog/unfinished-input-in-voice-agents)

Esperar entradas que vêm em partes.


<a id="barge-in"></a>
### What is barge-in in a voice AI agent?

[Ler](https://outcomeschool.com/blog/what-is-barge-in-in-a-voice-ai-agent)

O usuário interrompe o agente.

- **Pré-requisitos:** [Turn taking](13-agente-de-voz.md#turn-taking)
- **Pratique em:** [Especialização: agente de voz "Onde está meu pedido?"](../projetos/06-especializacao-agente-de-voz/README.md)

<a id="noise-vs-interruption"></a>
### How does a voice agent tell a real interruption from a cough or background noise?

[Ler](https://outcomeschool.com/blog/interruption-vs-background-noise)

Separar interrupção de ruído.


<a id="backchannels"></a>
### What are backchannels, and why should "mm-hmm" not stop the agent?

[Ler](https://outcomeschool.com/blog/backchannels-in-voice-agents)

Sinais de escuta que não são interrupção.


<a id="stop-speaking"></a>
### How does a voice agent stop speaking instantly when interrupted?

[Ler](https://outcomeschool.com/blog/stopping-speech-on-interruption)

Parar o áudio na hora certa.


<a id="truncate-context"></a>
### How does a voice agent truncate its memory to only what the user actually heard?

[Ler](https://outcomeschool.com/blog/truncating-context-on-interruption)

O histórico deve ter só o que o usuário ouviu.


<a id="false-interruption"></a>
### How does a voice agent recover from a false interruption?

[Ler](https://outcomeschool.com/blog/false-interruption-recovery)

Retomar quando a interrupção não era real.


<a id="latency-budget"></a>
### How do you build a latency budget for a voice AI agent?

[Ler](https://outcomeschool.com/blog/voice-agent-latency-budget)

Dividir o tempo máximo entre cada etapa. Técnica que vale para qualquer agente.

- **Pré-requisitos:** [Voice design](13-agente-de-voz.md#voice-design), [Prefill decode](10-latencia-e-custo.md#prefill-decode)
- **Pratique em:** [Especialização: agente de voz "Onde está meu pedido?"](../projetos/06-especializacao-agente-de-voz/README.md)

<a id="voice-latency"></a>
### How does the voice-to-voice latency of a voice agent get measured?

[Ler](https://outcomeschool.com/blog/voice-to-voice-latency)

Como medir a latência percebida.


<a id="ttfa"></a>
### Why does the time-to-first-audio matter more than total response time?

[Ler](https://outcomeschool.com/blog/time-to-first-audio)

O primeiro som importa mais que o tempo total.

- **Pratique em:** [Especialização: agente de voz "Onde está meu pedido?"](../projetos/06-especializacao-agente-de-voz/README.md)

<a id="sentence-chunking"></a>
### How does sentence chunking feed LLM output into TTS faster?

[Ler](https://outcomeschool.com/blog/sentence-chunking-for-tts)

Mandar frase a frase para a síntese de voz.


<a id="streaming-tts"></a>
### How does a TTS model start speaking before the full sentence arrives?

[Ler](https://outcomeschool.com/blog/streaming-tts)

Síntese de voz em streaming.

- **Pré-requisitos:** [Streaming](02-como-llms-funcionam.md#streaming)
- **Pratique em:** [Especialização: agente de voz "Onde está meu pedido?"](../projetos/06-especializacao-agente-de-voz/README.md)

<a id="speculative-generation"></a>
### How does speculative LLM generation start replying before the user finishes?

[Ler](https://outcomeschool.com/blog/speculative-generation-in-voice-agents)

Começar a pensar a resposta antes do fim da fala.


<a id="filler-phrases"></a>
### How do filler phrases hide latency in a voice agent?

[Ler](https://outcomeschool.com/blog/filler-phrases-in-voice-agents)

"Só um instante..." para esconder espera.


<a id="slow-tools"></a>
### How does a voice agent hide the delay of a slow tool call?

[Ler](https://outcomeschool.com/blog/slow-tool-calls-in-voice-agents)

Lidar com ferramentas lentas sem silêncio constrangedor.


<a id="voice-prompt"></a>
### How do you write a system prompt for a voice agent, not a chat bot?

[Ler](https://outcomeschool.com/blog/voice-agent-system-prompt)

Prompt para fala: frases curtas, sem markdown.

- **Pratique em:** [Especialização: agente de voz "Onde está meu pedido?"](../projetos/06-especializacao-agente-de-voz/README.md)

<a id="voice-function-calling"></a>
### How does function calling work in a voice AI agent?

[Ler](https://outcomeschool.com/blog/function-calling-in-voice-agents)

Ferramentas no meio de uma conversa falada.

- **Pré-requisitos:** [Function calling](06-agentes-e-ferramentas.md#function-calling), [Voice design](13-agente-de-voz.md#voice-design)
- **Pratique em:** [Especialização: agente de voz "Onde está meu pedido?"](../projetos/06-especializacao-agente-de-voz/README.md)

<a id="structured-inputs"></a>
### How does a voice agent handle structured inputs like dates, numbers, and addresses?

[Ler](https://outcomeschool.com/blog/structured-inputs-in-voice-agents)

Datas, números e endereços falados.

- **Pratique em:** [Especialização: agente de voz "Onde está meu pedido?"](../projetos/06-especializacao-agente-de-voz/README.md)

<a id="confirm-correct"></a>
### How does a voice agent confirm and correct misheard information?

[Ler](https://outcomeschool.com/blog/confirm-and-correct-in-voice-agents)

Confirmar o que foi entendido.


<a id="conversation-state"></a>
### How does a voice agent manage conversation state across a long call?

[Ler](https://outcomeschool.com/blog/conversation-state-in-voice-agents)

Estado ao longo de uma ligação longa.


<a id="voice-handoffs"></a>
### How do multi-agent handoffs work in a voice AI system?

[Ler](https://outcomeschool.com/blog/multi-agent-handoffs-in-voice-ai)

Passar a ligação entre agentes especialistas.


<a id="call-ending"></a>
### How does a voice agent decide when to end the call?

[Ler](https://outcomeschool.com/blog/call-ending-in-voice-agents)

Encerrar a ligação na hora certa.


<a id="pronunciation"></a>
### How do pronunciation dictionaries fix how TTS says names and brands?

[Ler](https://outcomeschool.com/blog/pronunciation-dictionaries-for-tts)

Pronunciar nomes e marcas corretamente.


<a id="keyword-boosting"></a>
### How does keyword boosting help ASR recognize domain words?

[Ler](https://outcomeschool.com/blog/keyword-boosting-in-asr)

Ajudar o reconhecimento de fala com termos do domínio.


<a id="accents-noise"></a>
### How does a voice agent handle accents and noisy environments?

[Ler](https://outcomeschool.com/blog/accents-and-noise-in-voice-agents)

Sotaques e ambientes barulhentos.


<a id="language-switching"></a>
### How does a voice agent detect and switch the user's language mid-call?

[Ler](https://outcomeschool.com/blog/language-switching-in-voice-agents)

Trocar de idioma no meio da ligação.


<a id="phone-calls"></a>
### How does a voice AI agent answer a phone call?

[Ler](https://outcomeschool.com/blog/phone-calls-in-voice-agents)

Ligar o agente à telefonia.


<a id="sip-rtp"></a>
### How do SIP and RTP carry a phone call to a voice agent?

[Ler](https://outcomeschool.com/blog/sip-and-rtp)

Os protocolos da telefonia.


<a id="dtmf"></a>
### How does DTMF keypad input work in a voice agent?

[Ler](https://outcomeschool.com/blog/dtmf-in-voice-agents)

Teclas do telefone como entrada.


<a id="amd"></a>
### How does voicemail and answering machine detection work?

[Ler](https://outcomeschool.com/blog/answering-machine-detection)

Detectar caixa postal.


<a id="outbound"></a>
### How does an outbound calling voice agent work?

[Ler](https://outcomeschool.com/blog/outbound-calling-voice-agent)

Agente que faz ligações.


<a id="call-transfer"></a>
### How does a voice agent transfer a call to a human with context?

[Ler](https://outcomeschool.com/blog/call-transfer-with-context)

Transferir para humano levando o contexto. O "escalonamento" da voz.

- **Pré-requisitos:** [Human-in-the-loop](06-agentes-e-ferramentas.md#hitl)
- **Usado no fluxo:** [12 · Planejar o rollout](../fluxo/12-rollout.md) (aprofundar)
- **Pratique em:** [Especialização: agente de voz "Onde está meu pedido?"](../projetos/06-especializacao-agente-de-voz/README.md)

<a id="voice-eval"></a>
### How do you evaluate a voice AI agent?

[Ler](https://outcomeschool.com/blog/voice-agent-evaluation)

Evals para voz.

- **Pré-requisitos:** [Agent evaluation](08-avaliacao-e-observabilidade.md#agent-evaluation)
- **Pratique em:** [Especialização: agente de voz "Onde está meu pedido?"](../projetos/06-especializacao-agente-de-voz/README.md)

<a id="simulated-callers"></a>
### How do simulated callers test a voice agent automatically?

[Ler](https://outcomeschool.com/blog/simulated-caller-testing)

Testar com ligações simuladas em escala.

- **Pratique em:** [Especialização: agente de voz "Onde está meu pedido?"](../projetos/06-especializacao-agente-de-voz/README.md)

<a id="voice-metrics"></a>
### What metrics matter for a production voice agent?

[Ler](https://outcomeschool.com/blog/voice-agent-metrics)

Métricas de produção para voz.


<a id="voice-debugging"></a>
### How do you debug a bad voice agent call with traces and recordings?

[Ler](https://outcomeschool.com/blog/debugging-voice-agent-calls)

Depurar uma ligação ruim com traces e gravações.


<a id="voice-guardrails"></a>
### How do guardrails keep a voice agent safe on live calls?

[Ler](https://outcomeschool.com/blog/voice-agent-guardrails)

Guardrails em ligações ao vivo.


<a id="voice-scaling"></a>
### How do you scale a voice AI agent to thousands of concurrent calls?

[Ler](https://outcomeschool.com/blog/scaling-voice-agents)

Escalar para milhares de ligações.


<a id="voice-cost"></a>
### What drives the cost per minute of a voice AI agent?

[Ler](https://outcomeschool.com/blog/voice-agent-cost-per-minute)

O que compõe o custo por minuto.

- **Pratique em:** [Especialização: agente de voz "Onde está meu pedido?"](../projetos/06-especializacao-agente-de-voz/README.md)
