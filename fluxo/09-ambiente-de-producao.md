# Passo 09 · Montar o ambiente de produção

**Fase 3 · Construir, avaliar e provar em produção**

[← 08 Hillclimbing nos evals](08-hillclimbing.md) · [Fluxo](README.md) · [10 Rodar em modo sombra →](10-modo-sombra.md)

> Levar MCPs, containers e runtime para produção, ligados aos sistemas reais.

## O que acontece

- Promover servidores MCP, containers e runtime do teste para produção.
- Apontar as ferramentas para os sistemas de registro com credenciais de produção.
- Integrar com sistemas ao redor (gestão de casos, tickets, documentos).
- Implementar gatilho, tela de revisão, identidade do agente, controles de acesso e permissões.
- Smoke test: o agente alcança todas as ferramentas e fecha um caso.

## Entregáveis

- [ ] Ambiente de produção funcionando
- [ ] Smoke test aprovado

Template: [`templates/runbook.md`](../templates/runbook.md)

## O que você precisa saber

**Essencial** (sem isso você trava neste passo):

- [Agent security](../temas/09-seguranca-e-confianca.md#agent-security): Sandbox, menor privilégio e ferramentas confiáveis. Corresponde ao desenho do runtime e das permissões.
- [Prompt injection](../temas/09-seguranca-e-confianca.md#prompt-injection): Instruções maliciosas escondidas em dados. O maior risco quando o agente lê e-mails, documentos ou páginas.
- [Guardrails](../temas/09-seguranca-e-confianca.md#guardrails) `visto`: Verificações antes e depois do modelo. Uma das camadas de controle compensatório.
- [Model serving](../temas/12-system-design-e-infra.md#model-serving) `visto`: Colocar um modelo atrás de uma API confiável e escalável.
- [LLM gateway](../temas/12-system-design-e-infra.md#llm-gateway): Uma porta única para modelos: roteamento, limites, custos e logs. Peça típica da plataforma compartilhada.
- [Prompt caching](../temas/04-prompt-e-contexto.md#prompt-caching): Reaproveitar a parte fixa do prompt entre chamadas. Corta custo e latência com quase nenhum esforço.
- [Segurança de agentes de código](../temas/15-ai-sdlc.md#sdlc-seguranca): Sandboxes, políticas, credenciais de curta duração, guias de segurança para agentes de código e planejamento pós-quântico. Para o FDE: Times de segurança do cliente vão perguntar como você roda agentes no ambiente deles.

**Para aprofundar** (quando o caso pedir):

- [Jailbreaking](../temas/09-seguranca-e-confianca.md#jailbreaking)
- [Data poisoning](../temas/09-seguranca-e-confianca.md#data-poisoning)
- [Semantic cache](../temas/05-rag.md#semantic-cache)
- [Inference optimization](../temas/10-latencia-e-custo.md#inference-optimization)
- [LLMOps](../temas/12-system-design-e-infra.md#llmops)
- [Revisão de código na era agêntica](../temas/15-ai-sdlc.md#sdlc-revisao)

## Autoavaliação: eu consigo...

- [ ] Subir o agente com identidade própria e só as permissões necessárias.
- [ ] Testar o agente contra prompt injection vindo dos dados.
- [ ] Escrever e rodar um smoke test de ponta a ponta.

## Perguntas para fazer ao cliente

- Qual sistema de tickets/casos o agente deve usar para registrar o que fez?

## Decisões que aparecem aqui

- [Está lento ou caro demais. O que fazer?](../caminhos/decisoes.md#d-latencia)

## Onde praticar

- [Agente de análise de reembolso (fluxo completo)](../projetos/04-agente-de-reembolso/README.md)
- [Produção e operação da plataforma Aurora](../projetos/05-producao-e-operacao/README.md)

## Minhas notas

_Escreva aqui o que aprendeu ao aplicar este passo num projeto._
