# Passo 12 · Planejar o rollout

**Fase 5 · Sustentar**

[← 11 Fechar a aprovação de go-live](11-go-live.md) · [Fluxo](README.md) · [13 Manter o agente →](13-manter.md)

> Colocar o agente para trabalhar de forma gradual, reversível e com gente treinada.

## O que acontece

- Padrão: tudo de uma vez, por tipo de caso (começando pelos melhores no modo sombra) ou piloto com prazo.
- Agentes regulados costumam estrear com revisão humana de parte ou de tudo, que diminui conforme a evidência cresce.
- Planejar casos em andamento e um gatilho de rollback que o plantão aciona sem reunião.
- Treinar: o que o agente faz e não faz, como escalar, como sobrescrever (sobrescrever é esperado).
- Gestão da mudança: para cada grupo, o que fica mais fácil, o que muda e o que continua com eles.

## Entregáveis

- [ ] Plano de rollout com gatilho de rollback
- [ ] Material de treinamento por grupo de usuários

Template: [`templates/runbook.md`](../templates/runbook.md)

## O que você precisa saber

**Essencial** (sem isso você trava neste passo):

- [Human-in-the-loop](../temas/06-agentes-e-ferramentas.md#hitl) `visto`: Pausar para aprovação humana em ações de risco ou irreversíveis. Obrigatório em setor regulado.
- [Guardrails](../temas/09-seguranca-e-confianca.md#guardrails) `visto`: Verificações antes e depois do modelo. Uma das camadas de controle compensatório.
- [LLM routing](../temas/03-escolha-de-modelo.md#llm-routing) `visto`: Mandar cada pedido para o modelo certo (barato quando dá, forte quando precisa). Alavanca de custo em produção.

**Para aprofundar** (quando o caso pedir):

- [Semantic cache](../temas/05-rag.md#semantic-cache)
- [Call transfer](../temas/13-agente-de-voz.md#call-transfer)
- [Pessoas, papéis e adoção](../temas/15-ai-sdlc.md#sdlc-pessoas)

## Autoavaliação: eu consigo...

- [ ] Escolher o padrão de rollout a partir dos dados do modo sombra.
- [ ] Definir um gatilho de rollback objetivo.

## Perguntas para fazer ao cliente

- O que muda no seu dia quando o agente estiver rodando?

## Decisões que aparecem aqui

- [Como ligar o agente em produção?](../caminhos/decisoes.md#d-rollout)

## Onde praticar

- [Agente de análise de reembolso (fluxo completo)](../projetos/04-agente-de-reembolso/README.md)
- [Produção e operação da plataforma Aurora](../projetos/05-producao-e-operacao/README.md)

## Minhas notas

_Escreva aqui o que aprendeu ao aplicar este passo num projeto._
