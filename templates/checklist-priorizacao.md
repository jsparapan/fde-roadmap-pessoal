# Checklist de priorização · <nome do caso>

Data: ____ · Responsável: ____

## Estratégia
- Ambição (quão longe, quão rápido): ____
- Ritmo: [ ] incremental  [ ] transformação em paralelo  [ ] construção nativa em IA

## Portão 1 · Tem formato de agente?

Antes, descarte o mais simples (avalie passo a passo do processo):

| Alternativa | Resolve? | Por quê |
|---|---|---|
| Produto pronto | | |
| Modelo de ML (previsão) | | |
| Solver de otimização | | |
| Código comum (passos determinísticos) | | |
| Uma chamada de API (classificar/resumir/extrair) | | |

**Técnico**
- [ ] Orquestração de vários passos
- [ ] Exige julgamento, não regras fixas
- [ ] Dirigível por SOP ou política
- [ ] Saída estruturada e verificável
- [ ] Gatilho, entrada e "pronto" definíveis

**Comercial**
- [ ] Valor de negócio mensurável: ____
- [ ] Volume que paga o ROI: ____ casos/mês
- [ ] Perfil de erro tolerável
- [ ] Controles compensatórios (maker-checker, conciliações): ____
- [ ] Relevante no próximo ano

## Portão 2 · Está pronto para construir?

| Item | Status (ok / data prevista) | Dono |
|---|---|---|
| APIs nomeadas | | |
| Credenciais e rotas de rede confirmadas | | |
| Ambiente de teste espelhando produção | | |
| SOPs atuais | | |
| Lógica de decisão documentada | | |
| Conhecimento tácito de casos de borda mapeado | | |
| Leitura de dados de produção (com snapshots) | | |
| DRI de negócio que resolve impasses | | |
| SMEs com horas semanais | | |
| Engenheiro para conectores | | |
| Patrocinador executivo | | |
| Revisão de segurança e compliance iniciada | | |

## Decisão
[ ] Construir  [ ] Adiar (até ____)  [ ] Redirecionar para ____  [ ] Backlog

Justificativa:
