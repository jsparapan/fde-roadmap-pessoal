# P0 · Sua bancada de engenharia agêntica

**Nível:** Começo · **Duração estimada:** 1 semana

[← Projetos](../README.md)

**Antes de começar, termine:** [M4 · Construir com agentes de código (AI SDLC)](../../estudo/M04-construir-com-agentes-de-codigo.md)

## O problema do cliente

Antes de atender a Aurora, você precisa de um jeito confiável de construir rápido com agentes de código: um repositório com contexto, skills, testes que o agente não consegue afrouxar, revisão automática e noção de quanto cada sessão custa.

## A lição de FDE

O FDE entrega protótipo em dias porque domina o próprio AI SDLC. Esta bancada vira a base de todos os outros projetos e aplica, em pequeno, os temas da série Build without limits: qualidade no harness, verificação, revisão, contexto, custo e sessões paralelas.

## Passos do fluxo exercitados

- [06 · Construir o protótipo](../../fluxo/06-prototipo.md)
- [07 · Criar os evals](../../fluxo/07-evals.md)
- [08 · Hillclimbing nos evals](../../fluxo/08-hillclimbing.md)

## Temas que você vai aplicar

[Claude code](../../temas/07-engenharia-agentica.md#claude-code), [Harness](../../temas/07-engenharia-agentica.md#harness), [Agent skills](../../temas/06-agentes-e-ferramentas.md#agent-skills) `visto`, [Qualidade embutida no harness](../../temas/15-ai-sdlc.md#sdlc-harness-qualidade), [Verificação do que o agente produz](../../temas/15-ai-sdlc.md#sdlc-verificacao), [Revisão de código na era agêntica](../../temas/15-ai-sdlc.md#sdlc-revisao), [Contexto para agentes de código](../../temas/15-ai-sdlc.md#sdlc-contexto), [Skills, mods e plugins](../../temas/15-ai-sdlc.md#sdlc-skills-mods), [Custo e tokens de agentes de código](../../temas/15-ai-sdlc.md#sdlc-custo), [Sessões paralelas e controle de versão](../../temas/15-ai-sdlc.md#sdlc-paralelismo), [Segurança de agentes de código](../../temas/15-ai-sdlc.md#sdlc-seguranca)

## Dados

O próprio repositório fde-roadmap-pessoal e as pastas dos projetos.

## Entregáveis

- [ ] Arquivo de contexto do repositório para o agente (convenções, como rodar testes, o que nunca fazer)
- [ ] Duas ou três skills próprias (ex.: "criar harness de eval", "abrir projeto a partir do template")
- [ ] Testes com pelo menos um teste baseado em propriedades e uma regra que impede o agente de editar testes sem aprovação
- [ ] Revisão automática de PR (local e em CI) e um revisor agendado do repositório
- [ ] Registro de custo/tokens por sessão e uma nota sobre onde o custo se concentra

## Roteiro de implementação

1. [ ] Ler o tema de qualidade no harness e a edição #6 da série.
2. [ ] Escrever o arquivo de contexto do repositório e testar se o agente o segue.
3. [ ] Criar um pacote Python mínimo compartilhado (ex.: `aurora_kit`) com um teste comum e um teste baseado em propriedades (Hypothesis).
4. [ ] Adicionar uma trava (hook ou regra de revisão) que bloqueia mudanças em testes sem aprovação.
5. [ ] Criar duas skills próprias e usá-las para gerar a pasta do P1.
6. [ ] Configurar revisão de PR com evidência (o revisor só aponta problema com teste ou comando que reproduz).
7. [ ] Implementar a receita de revisor agendado do repositório.
8. [ ] Rodar duas sessões em paralelo com git worktrees e anotar as armadilhas.
9. [ ] Medir custo/tokens de uma semana de uso e registrar onde ele se concentra.

## Pronto quando

- [ ] Um agente novo consegue abrir o repositório e criar a pasta de um projeto seguindo suas convenções
- [ ] Nenhum PR passa sem testes verdes e revisão
- [ ] Você sabe quanto custou a semana

## Stack sugerida

Claude Code (ou outro agente de código), Git worktrees, pytest + Hypothesis, GitHub Actions. (Sugestão; troque pelo que fizer sentido.)

## Extensões

- Um grafo de código (MCP) para quando o P4 tiver o legado PHP.
- Escrever o seu próprio "Open Factory Spec" da bancada.

## Diário do projeto

| Data | Versão | Nota no eval | O que mudei | Próximo passo |
|---|---|---|---|---|
| | v1 | | | |
