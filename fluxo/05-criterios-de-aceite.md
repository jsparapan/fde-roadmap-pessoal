# Passo 05 · Desenhar os critérios de aceite

**Fase 2 · Descobrir e desenhar**

[← 04 Desenhar a plataforma do agente](04-plataforma.md) · [Fluxo](README.md) · [06 Construir o protótipo →](06-prototipo.md)

> Combinar por escrito, antes de construir, o que precisa ser verdade para ir a produção.

## O que acontece

- Precisão (com amostragem e regressão), erros críticos em níveis de risco, checkpoints humanos, permissões, forma de interação e métricas de negócio com linha de base.
- Metas são ponto de partida: ajuste com experimentos reais e trave a régua antes dos testes em produção.
- A régua é um portão para o go-live, não um teto: o agente continua melhorando depois.

## Entregáveis

- [ ] Documento de critérios de aceite assinado pelo negócio e por risco/compliance

Template: [`templates/criterios-de-aceite.md`](../templates/criterios-de-aceite.md)

## O que você precisa saber

**Essencial** (sem isso você trava neste passo):

- [Precision/recall](../temas/01-ml-essencial.md#precision-recall): Falso alarme vs erro que passou. Em setor regulado, deixar passar costuma custar mais: isso define o peso dos seus corretores.
- [Confusion matrix](../temas/01-ml-essencial.md#confusion-matrix): Tabela de acertos e erros por tipo. É a forma mais clara de mostrar ao cliente onde o agente erra.
- [LLM evaluation](../temas/08-avaliacao-e-observabilidade.md#llm-evaluation) `visto`: Métricas, benchmarks e métodos. A base para montar o golden dataset e o harness.
- [Agent evaluation](../temas/08-avaliacao-e-observabilidade.md#agent-evaluation): Avaliar resultado final e trajetória (ferramentas certas, ordem certa).
- [Human-in-the-loop](../temas/06-agentes-e-ferramentas.md#hitl) `visto`: Pausar para aprovação humana em ações de risco ou irreversíveis. Obrigatório em setor regulado.
- [Guardrails](../temas/09-seguranca-e-confianca.md#guardrails) `visto`: Verificações antes e depois do modelo. Uma das camadas de controle compensatório.

**Para aprofundar** (quando o caso pedir):

- [LLM as judge](../temas/08-avaliacao-e-observabilidade.md#llm-as-judge) `visto`
- [RAG evaluation](../temas/08-avaliacao-e-observabilidade.md#rag-evaluation) `visto`
- [Verificação do que o agente produz](../temas/15-ai-sdlc.md#sdlc-verificacao)
- [Spec-driven development e planos](../temas/15-ai-sdlc.md#sdlc-sdd)

## Autoavaliação: eu consigo...

- [ ] Separar erro crítico de erro tolerável junto com risco/compliance.
- [ ] Definir metas de precisão que dá para medir com o golden dataset.
- [ ] Explicar por que travar a régua evita atraso.

## Perguntas para fazer ao cliente

- Qual erro seria inaceitável mesmo uma vez?
- Qual precisão o processo humano tem hoje?
- O que o agente nunca pode fazer sozinho?

## Onde praticar

- [Triagem de mensagens de clientes](../projetos/01-triagem-de-mensagens/README.md)
- [Agente de análise de reembolso (fluxo completo)](../projetos/04-agente-de-reembolso/README.md)

## Minhas notas

_Escreva aqui o que aprendeu ao aplicar este passo num projeto._
