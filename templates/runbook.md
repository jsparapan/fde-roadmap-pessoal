# Runbook · <nome do agente>

Dono: ____ (tech lead) + ____ (líder dos SMEs) · Plantão: ____

## Visão geral
- O que o agente faz:
- Gatilho:
- Sistemas e servidores MCP:
- Onde ver traces e painéis:

## Rollout
- Padrão: [ ] tudo de uma vez  [ ] por tipo de caso  [ ] piloto até ____
- Revisão humana atual: ____% dos casos, critério para reduzir: ____
- Casos em andamento na virada:

## Gatilho de rollback (acionável sem reunião)
- Condição objetiva:
- Como executar:
- Quem avisar:

## Mudanças (release)
1. Mudança de prompt, ferramenta ou modelo abre PR.
2. Eval de regressão roda no CI; nota não pode cair abaixo de ____.
3. Liberação em etapas: ____.

## Monitoramento
| Sinal | Limite | Ação |
|---|---|---|
| QA por amostragem | | |
| Drift | | |
| Custo por caso | | |
| Taxa de escalonamento | | |

## Manutenção
- [ ] Erros achados em revisão viram casos no golden dataset
- [ ] SOP mudou → instruções do agente mudam (e vice-versa)
- [ ] Troca de modelo documentada abaixo

## Histórico de incidentes e trocas de modelo
| Data | O que houve | Ação | Lição |
|---|---|---|---|
