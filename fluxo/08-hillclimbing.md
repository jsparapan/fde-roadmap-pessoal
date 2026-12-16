# Passo 08 · Hillclimbing nos evals

**Fase 3 · Construir, avaliar e provar em produção**

[← 07 Criar os evals](07-evals.md) · [Fluxo](README.md) · [09 Montar o ambiente de produção →](09-ambiente-de-producao.md)

> Melhorar o agente em ciclos até bater os critérios de aceite.

## O que acontece

- Ciclo de quatro etapas: rodar o conjunto completo (várias tentativas por caso), ler os traces, agrupar falhas e corrigir o modo mais comum primeiro, corrigir as peças (prompt, ferramentas, skills) e rodar tudo de novo.
- Às vezes o gabarito está errado: o agente pode estar certo por uma política mais nova.
- Versões numeradas, orçamento e regra de parada; subconjuntos pequenos para checagem rápida.

## Entregáveis

- [ ] Histórico de versões com nota por versão
- [ ] Lista de modos de falha e correções

## O que você precisa saber

**Essencial** (sem isso você trava neste passo):

- [Observability](../temas/08-avaliacao-e-observabilidade.md#observability) `visto`: Traces, spans e métricas. Sem isso não dá para ler o que o agente fez nem fazer hillclimbing.
- [Agent loop](../temas/06-agentes-e-ferramentas.md#agent-loop) `visto`: Pensar, agir, observar, repetir. Entender o loop é entender os traces que você vai ler no hillclimbing.
- [System prompt](../temas/04-prompt-e-contexto.md#system-prompt) `visto`: A instrução fixa que define papel, regras e formato. É a primeira peça que você ajusta no hillclimbing.
- [Lost in the middle](../temas/02-como-llms-funcionam.md#lost-in-the-middle): Informação no meio de contextos longos é mais esquecida. Motivo para não "jogar tudo no prompt".
- [Hallucination](../temas/02-como-llms-funcionam.md#hallucination) `visto`: Por que o modelo inventa com confiança. Você vai explicar isso em toda primeira reunião.
- [Reranker](../temas/05-rag.md#reranker) `visto`: Um segundo modelo reordena os candidatos. Um dos ganhos mais baratos de qualidade.
- [Contextual retrieval](../temas/05-rag.md#contextual-retrieval): Acrescentar contexto do documento a cada chunk antes de indexar. Reduz buscas que trazem o trecho errado.
- [Claude code](../temas/07-engenharia-agentica.md#claude-code): Agente de código. No fluxo da Anthropic, ajuda a revisar rodadas de eval e propor correções.
- [Revisão de código na era agêntica](../temas/15-ai-sdlc.md#sdlc-revisao): Quando gerar código fica barato, revisar vira o gargalo. PRs menores, revisores agênticos que exigem evidência e revisão agendada do repositório. Para o FDE: Você vai entregar protótipos em dias com agentes de código; precisa revisar rápido sem deixar passar erro no código do cliente.

**Para aprofundar** (quando o caso pedir):

- [Self consistency](../temas/04-prompt-e-contexto.md#self-consistency)
- [Context compaction](../temas/04-prompt-e-contexto.md#context-compaction)
- [Query rewriting](../temas/05-rag.md#query-rewriting)
- [HyDE](../temas/05-rag.md#hyde)
- [Reflection](../temas/06-agentes-e-ferramentas.md#reflection)
- [Loop engineering](../temas/07-engenharia-agentica.md#loop-engineering)
- [Fine tuning](../temas/11-fine-tuning.md#fine-tuning) `visto`
- [ColBERT](../temas/05-rag.md#colbert)
- [Custo e tokens de agentes de código](../temas/15-ai-sdlc.md#sdlc-custo)

## Autoavaliação: eu consigo...

- [ ] Ler um trace e dizer em que passo o agente errou e por quê.
- [ ] Agrupar 50 falhas em 3 a 5 modos e priorizar.
- [ ] Mostrar que uma correção não quebrou outra coisa.

## Perguntas para fazer ao cliente

- Este caso foi rotulado como X, mas a política nova diz Y. Qual vale?

## Decisões que aparecem aqui

- [O eval não sobe. Onde mexer?](../caminhos/decisoes.md#d-eval-falhando)

## Onde praticar

- [Triagem de mensagens de clientes](../projetos/01-triagem-de-mensagens/README.md)
- [Analista de dados conversacional (text-to-SQL + MCP)](../projetos/02-analista-de-dados-conversacional/README.md)
- [Assistente de políticas com RAG](../projetos/03-assistente-de-politicas-rag/README.md)
- [Agente de análise de reembolso (fluxo completo)](../projetos/04-agente-de-reembolso/README.md)

## Minhas notas

_Escreva aqui o que aprendeu ao aplicar este passo num projeto._
