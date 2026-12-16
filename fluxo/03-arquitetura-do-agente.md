# Passo 03 · Desenhar a arquitetura do agente

**Fase 2 · Descobrir e desenhar**

[← 02 Descobrir o caso de uso](02-descobrir.md) · [Fluxo](README.md) · [04 Desenhar a plataforma do agente →](04-plataforma.md)

> Redesenhar o processo para o agente e definir como ele decide, age e escala.

## O que acontece

- Reimaginar o processo: quais passos somem, quais entram e como o fluxo muda.
- Planejar a conexão com fluxos dependentes.
- Escrever o estado futuro com o mesmo detalhe do atual, para os SMEs compararem e confirmarem que nada caiu.
- Definir gatilhos, ferramentas, pontos de decisão, escalonamentos e eventual divisão em subagentes.

## Entregáveis

- [ ] Estado futuro do processo
- [ ] Diagrama de arquitetura do agente (gatilho → ferramentas → decisões → escalonamento)

Template: [`templates/ARD.md`](../templates/ARD.md)

## O que você precisa saber

**Essencial** (sem isso você trava neste passo):

- [Agent loop](../temas/06-agentes-e-ferramentas.md#agent-loop) `visto`: Pensar, agir, observar, repetir. Entender o loop é entender os traces que você vai ler no hillclimbing.
- [ReAct](../temas/06-agentes-e-ferramentas.md#react) `visto`: Raciocínio intercalado com ações. O padrão mais comum.
- [Plan execute](../temas/06-agentes-e-ferramentas.md#plan-execute): Planejar tudo antes e executar depois. Mais previsível em processos longos.
- [Human-in-the-loop](../temas/06-agentes-e-ferramentas.md#hitl) `visto`: Pausar para aprovação humana em ações de risco ou irreversíveis. Obrigatório em setor regulado.
- [Subagents](../temas/06-agentes-e-ferramentas.md#subagents) `visto`: Um agente principal delega partes a subagentes com contexto limpo. Decisão de arquitetura do Passo 03.
- [Prompt chaining](../temas/04-prompt-e-contexto.md#prompt-chaining): Quebrar a tarefa em chamadas encadeadas. Muitas vezes resolve sem precisar de um agente.
- [Graph engineering](../temas/07-engenharia-agentica.md#graph-engineering) `visto`: Modelar o fluxo como grafo de estados. Útil quando partes do processo são determinísticas.
- [RAG](../temas/05-rag.md#rag) `visto`: Buscar trechos relevantes e entregá-los ao modelo antes da resposta. Resolve "o modelo não conhece nossos dados".
- [Agentic RAG](../temas/05-rag.md#agentic-rag) `visto`: O agente decide quando, onde e quantas vezes buscar. Passo natural quando um RAG fixo não dá conta.

**Para aprofundar** (quando o caso pedir):

- [Reflection](../temas/06-agentes-e-ferramentas.md#reflection)
- [Multi agent](../temas/06-agentes-e-ferramentas.md#multi-agent) `visto`
- [Orchestration](../temas/06-agentes-e-ferramentas.md#orchestration) `visto`
- [Agent memory](../temas/06-agentes-e-ferramentas.md#agent-memory) `visto`
- [A2A](../temas/06-agentes-e-ferramentas.md#a2a)
- [Computer use](../temas/06-agentes-e-ferramentas.md#computer-use)
- [Deep research](../temas/06-agentes-e-ferramentas.md#deep-research) `visto`
- [Loop engineering](../temas/07-engenharia-agentica.md#loop-engineering)
- [Spec-driven development e planos](../temas/15-ai-sdlc.md#sdlc-sdd)

## Autoavaliação: eu consigo...

- [ ] Escolher entre workflow fixo, agente único e agente com subagentes, e justificar.
- [ ] Dizer onde entram pontos de aprovação humana e por quê.
- [ ] Desenhar o caminho de escalonamento quando o agente não tem certeza.

## Perguntas para fazer ao cliente

- Que passos de hoje só existem por limitação de sistema?
- Quais decisões são irreversíveis?
- Quem recebe o caso quando o agente escalar?

## Decisões que aparecem aqui

- [Workflow, agente único ou subagentes?](../caminhos/decisoes.md#d-arquitetura)
- [O sistema do cliente não tem API boa. E agora?](../caminhos/decisoes.md#d-legado)

## Onde praticar

- [Analista de dados conversacional (text-to-SQL + MCP)](../projetos/02-analista-de-dados-conversacional/README.md)
- [Agente de análise de reembolso (fluxo completo)](../projetos/04-agente-de-reembolso/README.md)

## Minhas notas

_Escreva aqui o que aprendeu ao aplicar este passo num projeto._
