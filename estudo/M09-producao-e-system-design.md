# M9 · Produção e system design

**Duração:** 2 semanas

[← M8](M08-modelos-latencia-e-custo.md) · [Plano](README.md) · [M10 →](M10-o-fluxo-do-fde.md)

> Desenhar o sistema inteiro e operá-lo: serving, gateway, observabilidade, drift, modo sombra e LLMOps.

## Temas essenciais

- [ ] [AI system design](../temas/12-system-design-e-infra.md#ai-system-design): Guia passo a passo de desenho de sistemas de IA, do mesmo autor. Base para a entrevista de system design. · [ler](https://github.com/amitshekhariitbhu/ai-system-design)
- [ ] [Model serving](../temas/12-system-design-e-infra.md#model-serving) `visto`: Colocar um modelo atrás de uma API confiável e escalável. · [ler](https://outcomeschool.com/blog/model-serving)
- [ ] [LLM gateway](../temas/12-system-design-e-infra.md#llm-gateway): Uma porta única para modelos: roteamento, limites, custos e logs. Peça típica da plataforma compartilhada. · [ler](https://outcomeschool.com/blog/llm-gateway)
- [ ] [Cloud vs device](../temas/12-system-design-e-infra.md#cloud-vs-device): Onde o modelo roda e por quê. Entra na decisão de hospedagem do Passo 04. · [ler](https://outcomeschool.com/blog/cloud-vs-on-device-model-deployment)
- [ ] [Shadow deployment](../temas/12-system-design-e-infra.md#shadow-deployment): Rodar o novo sistema em paralelo sem agir. É exatamente o Passo 10 do fluxo. · [ler](https://outcomeschool.com/blog/shadow-deployment)
- [ ] [LLMOps](../temas/12-system-design-e-infra.md#llmops): Operar sistemas com LLM: versões de prompt, evals de regressão, custo. É o dia a dia do Passo 13. · [ler](https://outcomeschool.com/blog/llmops-vs-mlops)
- [ ] [Drift](../temas/08-avaliacao-e-observabilidade.md#drift): Os dados mudam ou a regra muda. Explica por que o agente piora sozinho e por que monitorar sempre. · [ler](https://outcomeschool.com/blog/data-drift-vs-concept-drift)

## Exercício

Desenhe a arquitetura do agente de reembolso (gatilho, servidores MCP, runtime, gateway, observabilidade, hospedagem) e escreva o plano de modo sombra: como comparar agente e humano na mesma rubrica sem interferir no processo.

## Autoavaliação: eu consigo...

- [ ] Desenhar num quadro um sistema com LLM de ponta a ponta.
- [ ] Explicar modo sombra e por que entrar nele cedo.
- [ ] Montar um plano de eval de regressão para troca de modelo.

## Projeto liberado

- [Agente de análise de reembolso (fluxo completo)](../projetos/04-agente-de-reembolso/README.md)
- [Produção e operação da plataforma Aurora](../projetos/05-producao-e-operacao/README.md)

## Onde isso aparece no trabalho de FDE

Passos do fluxo (estudado no M10) que usam estes temas: [04 · Desenhar a plataforma do agente](../fluxo/04-plataforma.md), [09 · Montar o ambiente de produção](../fluxo/09-ambiente-de-producao.md), [10 · Rodar em modo sombra](../fluxo/10-modo-sombra.md), [12 · Planejar o rollout](../fluxo/12-rollout.md), [13 · Manter o agente](../fluxo/13-manter.md)

## Minhas notas

_O que aprendi, dúvidas, o que quero aprofundar._
