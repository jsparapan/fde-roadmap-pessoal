# P4 · Agente de análise de reembolso (fluxo completo)

**Nível:** Avançado · **Duração estimada:** 4–6 semanas

[← Projetos](../README.md)

**Antes de começar, termine:** [M7 · Segurança e confiança](../../estudo/M07-seguranca-e-confianca.md), [M9 · Produção e system design](../../estudo/M09-producao-e-system-design.md)

## O problema do cliente

Analistas da Aurora decidem pedidos de reembolso consultando três sistemas (pedidos, pagamentos, entregas) e a política vigente. É lento, inconsistente entre analistas e, às vezes, aprovam o que a política nega.

## A lição de FDE

O projeto-âncora: percorre os 13 passos do fluxo da Anthropic de ponta a ponta. Inclui construir um "sistema legado" do cliente em PHP + MySQL (o que você já domina), servidores MCP por sistema, maker-checker, golden dataset vindo de snapshots, hillclimbing, modo sombra e pacote de go-live.

## Passos do fluxo exercitados

- [01 · Priorizar o caso de uso](../../fluxo/01-priorizar.md)
- [02 · Descobrir o caso de uso](../../fluxo/02-descobrir.md)
- [03 · Desenhar a arquitetura do agente](../../fluxo/03-arquitetura-do-agente.md)
- [04 · Desenhar a plataforma do agente](../../fluxo/04-plataforma.md)
- [05 · Desenhar os critérios de aceite](../../fluxo/05-criterios-de-aceite.md)
- [06 · Construir o protótipo](../../fluxo/06-prototipo.md)
- [07 · Criar os evals](../../fluxo/07-evals.md)
- [08 · Hillclimbing nos evals](../../fluxo/08-hillclimbing.md)
- [09 · Montar o ambiente de produção](../../fluxo/09-ambiente-de-producao.md)
- [10 · Rodar em modo sombra](../../fluxo/10-modo-sombra.md)
- [11 · Fechar a aprovação de go-live](../../fluxo/11-go-live.md)
- [12 · Planejar o rollout](../../fluxo/12-rollout.md)

## Temas que você vai aplicar

[AI agent](../../temas/06-agentes-e-ferramentas.md#ai-agent) `visto`, [Agent loop](../../temas/06-agentes-e-ferramentas.md#agent-loop) `visto`, [ReAct](../../temas/06-agentes-e-ferramentas.md#react) `visto`, [Human-in-the-loop](../../temas/06-agentes-e-ferramentas.md#hitl) `visto`, [Reflection](../../temas/06-agentes-e-ferramentas.md#reflection), [MCP](../../temas/06-agentes-e-ferramentas.md#mcp) `visto`, [MCP vs API](../../temas/06-agentes-e-ferramentas.md#mcp-vs-api), [Agent skills](../../temas/06-agentes-e-ferramentas.md#agent-skills) `visto`, [Constrained decoding](../../temas/06-agentes-e-ferramentas.md#constrained-decoding), [Agent security](../../temas/09-seguranca-e-confianca.md#agent-security), [Guardrails](../../temas/09-seguranca-e-confianca.md#guardrails) `visto`, [LLM as judge](../../temas/08-avaliacao-e-observabilidade.md#llm-as-judge) `visto`, [Agent evaluation](../../temas/08-avaliacao-e-observabilidade.md#agent-evaluation), [Observability](../../temas/08-avaliacao-e-observabilidade.md#observability) `visto`, [Shadow deployment](../../temas/12-system-design-e-infra.md#shadow-deployment), [Subagents](../../temas/06-agentes-e-ferramentas.md#subagents) `visto`, [Entender bases de código e legado](../../temas/15-ai-sdlc.md#sdlc-conhecimento-codigo), [Revisão de código na era agêntica](../../temas/15-ai-sdlc.md#sdlc-revisao)

## Dados

Pedidos, pagamentos e entregas da Olist carregados no MySQL do "legado"; pedidos de reembolso gerados a partir de avaliações negativas reais, com decisões rotuladas por você seguindo a política do P3.

## Entregáveis

- [ ] Checklist de priorização + ARD completo + estado atual e futuro
- [ ] Legado Aurora: API PHP + MySQL (pedidos, pagamentos, entregas, tickets)
- [ ] Servidores MCP: `aurora-pedidos`, `aurora-pagamentos` + `aurora-politicas` (P3)
- [ ] Critérios de aceite com erro crítico (aprovar o que a política nega) e checkpoint humano acima de um valor
- [ ] Golden dataset a partir de snapshot do MySQL servido por MCPs simulados
- [ ] Histórico de hillclimbing por versão
- [ ] Modo sombra: replay de casos novos com decisão "humana" registrada e comparação na mesma rubrica
- [ ] Documento de go/no-go e runbook

## Roteiro de implementação

1. [ ] Passo 01: preencher o checklist de priorização e provar que este caso é agent-shaped (diferente do P1).
2. [ ] Passo 02: escrever o SOP do analista e o ARD; medir a linha de base (tempo, taxa de erro simulada).
3. [ ] Construir o legado em PHP + MySQL com uma API REST simples e alguns defeitos realistas (campos inconsistentes, datas em formatos diferentes).
4. [ ] Fingir que o legado não é seu: mapear o código com uma ferramenta de grafo/busca semântica e escrever a documentação que faltaria num cliente real (arqueologia de código).
5. [ ] Passo 03: redesenhar o processo; decidir agente único vs subagentes; marcar ações irreversíveis.
6. [ ] Passo 04: servidores MCP por sistema com ferramentas por tarefa; credenciais só de leitura, exceto `registrar_decisao`.
7. [ ] Passo 05: critérios de aceite por escrito, antes de construir.
8. [ ] Passo 06: protótipo do dia zero (prompt a partir do SOP + ferramentas + política via P3).
9. [ ] Passo 07: snapshot do MySQL + MCPs simulados que servem o snapshot; golden dataset com ~150 casos e motivo de cada decisão; conjunto guardado.
10. [ ] Passo 08: hillclimbing com traces; registrar um caso em que o gabarito estava errado.
11. [ ] Passo 09: subir tudo em containers apontando para o legado "de produção"; smoke test.
12. [ ] Passo 10: modo sombra com um gerador de casos novos; comparar agente vs analista na mesma rubrica.
13. [ ] Passos 11–12: documento de go/no-go, plano de rollout por tipo de caso e gatilho de rollback.

## Pronto quando

- [ ] Todos os templates preenchidos com dados reais do projeto
- [ ] Erro crítico dentro da meta no conjunto guardado e no modo sombra
- [ ] Aprovação humana obrigatória acima do valor definido
- [ ] Alguém que não é você consegue rodar o runbook

## Stack sugerida

PHP + MySQL (legado), Python para agente e MCPs, Docker Compose, API do Claude (ou SDK de agentes), ferramenta de tracing. (Sugestão; troque pelo que fizer sentido.)

## Extensões

- Subagente revisor (maker-checker automático) antes da decisão final.
- Tela simples de revisão para o "SME" dar nota aos casos.

## Diário do projeto

| Data | Versão | Nota no eval | O que mudei | Próximo passo |
|---|---|---|---|---|
| | v1 | | | |
