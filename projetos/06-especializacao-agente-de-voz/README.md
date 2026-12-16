# P6 · Especialização: agente de voz "Onde está meu pedido?"

**Nível:** Especialização · **Duração estimada:** 2–4 semanas

[← Projetos](../README.md)

**Antes de começar, termine:** [M5 · Agentes, ferramentas e MCP](../../estudo/M05-agentes-e-ferramentas.md), [Especialização: Agentes de voz](../../caminhos/especializacoes.md#voz)

## O problema do cliente

A Aurora recebe muitas ligações perguntando sobre status de entrega. Quer um agente por voz que consulte o pedido e transfira para humano com contexto quando precisar.

## A lição de FDE

Aplicar o mesmo fluxo a voz, onde latência e turnos dominam. Reaproveita o MCP `aurora-pedidos` do P4.

## Passos do fluxo exercitados

- [03 · Desenhar a arquitetura do agente](../../fluxo/03-arquitetura-do-agente.md)
- [05 · Desenhar os critérios de aceite](../../fluxo/05-criterios-de-aceite.md)
- [06 · Construir o protótipo](../../fluxo/06-prototipo.md)
- [07 · Criar os evals](../../fluxo/07-evals.md)
- [10 · Rodar em modo sombra](../../fluxo/10-modo-sombra.md)

## Temas que você vai aplicar

[Voice design](../../temas/13-agente-de-voz.md#voice-design), [Cascata vs S2S](../../temas/13-agente-de-voz.md#cascaded-vs-s2s), [Latency budget](../../temas/13-agente-de-voz.md#latency-budget), [Time to first audio](../../temas/13-agente-de-voz.md#ttfa), [Endpointing](../../temas/13-agente-de-voz.md#endpointing), [Barge in](../../temas/13-agente-de-voz.md#barge-in), [Streaming TTS](../../temas/13-agente-de-voz.md#streaming-tts), [Voice prompt](../../temas/13-agente-de-voz.md#voice-prompt), [Voice function calling](../../temas/13-agente-de-voz.md#voice-function-calling), [Structured inputs](../../temas/13-agente-de-voz.md#structured-inputs), [Call transfer](../../temas/13-agente-de-voz.md#call-transfer), [Voice eval](../../temas/13-agente-de-voz.md#voice-eval), [Simulated callers](../../temas/13-agente-de-voz.md#simulated-callers), [Voice cost](../../temas/13-agente-de-voz.md#voice-cost)

## Dados

Pedidos da Olist via MCP do P4.

## Entregáveis

- [ ] Orçamento de latência por etapa
- [ ] Agente de voz em navegador (WebRTC) com consulta de pedido
- [ ] Transferência para humano com resumo
- [ ] Testes com chamadas simuladas

## Roteiro de implementação

1. [ ] Escolher cascata vs fala-para-fala com a árvore de decisão.
2. [ ] Montar o orçamento de latência antes de codar.
3. [ ] Protótipo no navegador com um framework de voz (ex.: Pipecat ou LiveKit Agents).
4. [ ] Ferramenta de pedido via MCP + confirmação de número de pedido falado.
5. [ ] Tratar interrupção (barge-in) e pausas longas.
6. [ ] Avaliação com chamadas simuladas e métricas de produção.

## Pronto quando

- [ ] Tempo até o primeiro áudio dentro do orçamento
- [ ] Confirma números de pedido corretamente nos testes

## Stack sugerida

Python, framework de agentes de voz, ASR/TTS em streaming, MCP do P4. (Sugestão; troque pelo que fizer sentido.)

## Extensões

- Telefonia real via SIP.
- Troca de idioma no meio da ligação.

## Diário do projeto

| Data | Versão | Nota no eval | O que mudei | Próximo passo |
|---|---|---|---|---|
| | v1 | | | |
