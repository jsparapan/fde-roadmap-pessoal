# P2 · Analista de dados conversacional (text-to-SQL + MCP)

**Nível:** Intermediário · **Duração estimada:** 2–3 semanas

[← Projetos](../README.md)

**Antes de começar, termine:** [M5 · Agentes, ferramentas e MCP](../../estudo/M05-agentes-e-ferramentas.md), [M6 · RAG e dados estruturados](../../estudo/M06-rag-e-dados.md)

## O problema do cliente

Gerentes da Aurora pedem números ao time de dados o dia inteiro ("quanto vendemos em eletrônicos em SP no último trimestre?"). Eles querem perguntar em português e receber o número certo, com o SQL para auditoria.

## A lição de FDE

Usa sua maior vantagem: modelagem analítica. A lição de FDE é desenhar ferramentas MCP por tarefa (consultar uma métrica da camada semântica) em vez de deixar o modelo escrever qualquer SQL, e medir por resultado executado, não por SQL parecido.

## Passos do fluxo exercitados

- [02 · Descobrir o caso de uso](../../fluxo/02-descobrir.md)
- [03 · Desenhar a arquitetura do agente](../../fluxo/03-arquitetura-do-agente.md)
- [04 · Desenhar a plataforma do agente](../../fluxo/04-plataforma.md)
- [06 · Construir o protótipo](../../fluxo/06-prototipo.md)
- [07 · Criar os evals](../../fluxo/07-evals.md)
- [08 · Hillclimbing nos evals](../../fluxo/08-hillclimbing.md)
- [09 · Montar o ambiente de produção](../../fluxo/09-ambiente-de-producao.md)

## Temas que você vai aplicar

[Text-to-SQL](../../temas/05-rag.md#text-to-sql), [MCP](../../temas/06-agentes-e-ferramentas.md#mcp) `visto`, [MCP vs API](../../temas/06-agentes-e-ferramentas.md#mcp-vs-api), [Function calling](../../temas/06-agentes-e-ferramentas.md#function-calling) `visto`, [Agent loop](../../temas/06-agentes-e-ferramentas.md#agent-loop) `visto`, [ReAct](../../temas/06-agentes-e-ferramentas.md#react) `visto`, [Context engineering](../../temas/04-prompt-e-contexto.md#context-engineering) `visto`, [Agent security](../../temas/09-seguranca-e-confianca.md#agent-security), [Prompt injection](../../temas/09-seguranca-e-confianca.md#prompt-injection), [Guardrails](../../temas/09-seguranca-e-confianca.md#guardrails) `visto`, [Agent evaluation](../../temas/08-avaliacao-e-observabilidade.md#agent-evaluation), [Observability](../../temas/08-avaliacao-e-observabilidade.md#observability) `visto`

## Dados

Tabelas da Olist carregadas no DuckDB (ou Postgres), com uma camada de modelos analíticos que você escreve (fatos de pedidos, dimensões de produto, cliente, tempo).

## Entregáveis

- [ ] ARD completo
- [ ] Camada semântica: modelos + dicionário de métricas documentado
- [ ] Servidor MCP `aurora-dados` com ferramentas por tarefa (listar_metricas, consultar_metrica, explicar_metrica, sql_somente_leitura com limites)
- [ ] Golden dataset de ~80 perguntas com resultado esperado (não SQL esperado)
- [ ] Harness com acurácia por execução + testes adversariais (injection, perguntas fora do escopo, PII)

## Roteiro de implementação

1. [ ] Carregar a Olist no DuckDB e construir 5–8 modelos analíticos com testes de qualidade.
2. [ ] Escrever o dicionário de métricas (definição, grão, filtros válidos): é o "SOP" deste agente.
3. [ ] Rodar uma sessão de descoberta simulada: liste 30 perguntas que um gerente faria.
4. [ ] Construir o servidor MCP com o SDK oficial, primeiro com 3 ferramentas por tarefa.
5. [ ] Agente v1 que usa só as ferramentas de métrica; medir no golden dataset.
6. [ ] Adicionar `sql_somente_leitura` para perguntas fora das métricas, com usuário read-only, timeout e LIMIT.
7. [ ] Criar casos adversariais: pergunta com instrução escondida, pedido de dados pessoais, pergunta impossível.
8. [ ] Hillclimbing lendo os traces; registrar modos de falha.
9. [ ] Adicionar tracing (OpenTelemetry ou ferramenta de observabilidade de LLM) e custo por pergunta.

## Pronto quando

- [ ] Acurácia por execução acima da meta no conjunto guardado
- [ ] Zero vazamento nos testes adversariais
- [ ] Cada resposta traz o SQL ou a métrica usada

## Stack sugerida

Python, DuckDB, dbt (opcional, se quiser usar o que já sabe), SDK Python de MCP, API do Claude. (Sugestão; troque pelo que fizer sentido.)

## Extensões

- Expor o mesmo MCP para um cliente de desktop e usar no dia a dia.
- Gráfico automático das respostas.

## Diário do projeto

| Data | Versão | Nota no eval | O que mudei | Próximo passo |
|---|---|---|---|---|
| | v1 | | | |
