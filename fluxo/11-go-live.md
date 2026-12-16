# Passo 11 · Fechar a aprovação de go-live

**Fase 4 · Go-live**

[← 10 Rodar em modo sombra](10-modo-sombra.md) · [Fluxo](README.md) · [12 Planejar o rollout →](12-rollout.md)

> Transformar a decisão de ir a produção em algo quase mecânico.

## O que acontece

- Critérios combinados no Passo 05 e evidências dos Passos 07–10 tornam o go/no-go quase mecânico.
- Registrar decisão e evidências; patrocinador e governança assinam.
- Onde costuma travar: falta um dono único da decisão, ou a operação não está pronta (sem dono, sem gatilho de rollback, sem time treinado, governança desatualizada).

## Entregáveis

- [ ] Documento de go/no-go com evidências e assinaturas

Template: [`templates/go-no-go.md`](../templates/go-no-go.md)

## O que você precisa saber

**Essencial** (sem isso você trava neste passo):

- [LLM evaluation](../temas/08-avaliacao-e-observabilidade.md#llm-evaluation) `visto`: Métricas, benchmarks e métodos. A base para montar o golden dataset e o harness.
- [Guardrails](../temas/09-seguranca-e-confianca.md#guardrails) `visto`: Verificações antes e depois do modelo. Uma das camadas de controle compensatório.
- [LLMOps](../temas/12-system-design-e-infra.md#llmops): Operar sistemas com LLM: versões de prompt, evals de regressão, custo. É o dia a dia do Passo 13.

**Para aprofundar** (quando o caso pedir):

- [Watermarking](../temas/09-seguranca-e-confianca.md#watermarking)
- [Medir o impacto real da IA](../temas/15-ai-sdlc.md#sdlc-medicao)

## Autoavaliação: eu consigo...

- [ ] Montar um pacote de evidências que um comitê de risco entende.
- [ ] Nomear dono da decisão e dono da operação antes da reunião.

## Perguntas para fazer ao cliente

- Quem assina? O que essa pessoa precisa ver para assinar?

## Onde praticar

- [Agente de análise de reembolso (fluxo completo)](../projetos/04-agente-de-reembolso/README.md)

## Minhas notas

_Escreva aqui o que aprendeu ao aplicar este passo num projeto._
