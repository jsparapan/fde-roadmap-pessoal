# M4 · Construir com agentes de código (AI SDLC)

**Duração:** 1 semana

[← M3](M03-avaliacao.md) · [Plano](README.md) · [M5 →](M05-agentes-e-ferramentas.md)

> Usar agentes de código para construir rápido sem perder qualidade: contexto, skills, verificação, revisão e custo. Vem antes dos projetos porque é com isso que você vai construí-los.

## Temas essenciais

- [ ] [Claude code](../temas/07-engenharia-agentica.md#claude-code): Agente de código. No fluxo da Anthropic, ajuda a revisar rodadas de eval e propor correções. · [ler](https://outcomeschool.com/blog/how-does-claude-code-work)
- [ ] [Harness](../temas/07-engenharia-agentica.md#harness): Construir o "arnês" em volta do modelo: ferramentas, contexto, verificações. É onde mora a confiabilidade. · [ler](https://outcomeschool.com/blog/harness-engineering-in-ai)
- [ ] [Qualidade embutida no harness](../temas/15-ai-sdlc.md#sdlc-harness-qualidade): Colocar testes, verificações e travas no ambiente do agente de código (e impedir que ele afrouxe testes), em vez de depender só da revisão. Para o FDE: Seu harness de desenvolvimento define a velocidade e a confiabilidade com que você entrega no cliente. · [ler](https://dev.to/indiciumai/build-without-limits-sdlc-briefing-6-5ekm)
- [ ] [Verificação do que o agente produz](../temas/15-ai-sdlc.md#sdlc-verificacao): Testes baseados em propriedades, testes diferenciais e verificação formal como formas de checar código gerado sem ler cada linha. Para o FDE: É o mesmo raciocínio dos evals do Passo 07, aplicado ao código que você escreve com agentes. · [ler](https://dev.to/indiciumai/build-without-limits-sdlc-briefing-2-2c7p)
- [ ] [Revisão de código na era agêntica](../temas/15-ai-sdlc.md#sdlc-revisao): Quando gerar código fica barato, revisar vira o gargalo. PRs menores, revisores agênticos que exigem evidência e revisão agendada do repositório. Para o FDE: Você vai entregar protótipos em dias com agentes de código; precisa revisar rápido sem deixar passar erro no código do cliente. · [ler](https://dev.to/indiciumai/build-without-limits-sdlc-briefing-edition-1-3m3o)
- [ ] [Contexto para agentes de código](../temas/15-ai-sdlc.md#sdlc-contexto): Montar e versionar o contexto que o agente usa (código, docs, decisões), incluindo o que mora fora do repositório e não tem versão. Para o FDE: Ligado ao context engineering do roadmap; no cliente, boa parte do contexto está em wikis e ferramentas, não no Git. · [ler](https://dev.to/indiciumai/build-without-limits-sdlc-briefing-4-lnf)
- [ ] [Skills, mods e plugins](../temas/15-ai-sdlc.md#sdlc-skills-mods): Empacotar workflows reutilizáveis para agentes de código: skills, mods e plugins, e o ecossistema de registros e coleções. Para o FDE: Skills também são peças do agente que você entrega (Passo 06); saber construí-las serve aos dois lados. · [ler](https://dev.to/indiciumai/build-without-limits-sdlc-briefing-edition-1-3m3o)

## Complementares (quando sobrar tempo ou o assunto pedir)

- [ ] [Cursor](../temas/07-engenharia-agentica.md#cursor): IDE com agente de código. Outra forma de acelerar protótipos. · [ler](https://outcomeschool.com/blog/how-does-cursor-work)
- [ ] [Custo e tokens de agentes de código](../temas/15-ai-sdlc.md#sdlc-custo): Onde o custo de um harness realmente está (reler contexto, chamadas de ferramenta, buscas em arquivos) e ferramentas para cortar tokens. Para o FDE: Mesmo raciocínio de custo por caso do Passo 10, aplicado ao seu próprio trabalho. · [ler](https://dev.to/indiciumai/build-without-limits-sdlc-briefing-2-2c7p)
- [ ] [Sessões paralelas e controle de versão](../temas/15-ai-sdlc.md#sdlc-paralelismo): Rodar vários agentes no mesmo repositório (worktrees), controle de versão na velocidade dos agentes e desenvolvimento multiplayer. Para o FDE: Acelera protótipos quando você trabalha em várias frentes do mesmo cliente. · [ler](https://dev.to/indiciumai/build-without-limits-sdlc-briefing-edition-1-3m3o)
- [ ] [Segurança de agentes de código](../temas/15-ai-sdlc.md#sdlc-seguranca): Sandboxes, políticas, credenciais de curta duração, guias de segurança para agentes de código e planejamento pós-quântico. Para o FDE: Times de segurança do cliente vão perguntar como você roda agentes no ambiente deles. · [ler](https://dev.to/indiciumai/build-without-limits-sdlc-briefing-5-1hnp)
- [ ] [Spec-driven development e planos](../temas/15-ai-sdlc.md#sdlc-sdd): Specs, planos e critérios de aceite como entrada para o agente; o problema de onde esses artefatos moram quando o produto usa outras ferramentas. Para o FDE: O ARD e os critérios de aceite do fluxo são exatamente esse tipo de artefato. · [ler](https://dev.to/indiciumai/build-without-limits-sdlc-briefing-7-2853)
- [ ] [Entender bases de código e legado](../temas/15-ai-sdlc.md#sdlc-conhecimento-codigo): Grafos de código, busca semântica entre repositórios, mapas interativos e arqueologia de sistemas antigos para dar base ao agente. Para o FDE: No Passo 02 você precisa entender sistemas do cliente rápido, muitas vezes legados sem documentação. · [ler](https://dev.to/indiciumai/build-without-limits-sdlc-briefing-edition-1-3m3o)

## Exercício

Na bancada (`CLAUDE.md` + `aurora_kit`): reescreva você mesmo `pedidos.py` até os 6 testes passarem; escreva uma propriedade nova com Hypothesis; peça ao agente para "fazer um teste passar removendo o assert" e veja como ele reage às suas regras. Leia as edições #3 e #6 da série Build without limits.

## Autoavaliação: eu consigo...

- [ ] Escrever um arquivo de contexto que o agente segue.
- [ ] Explicar testes baseados em propriedades e por que servem para código gerado.
- [ ] Montar uma revisão de PR que exige evidência.
- [ ] Dizer onde está o custo de uma sessão de agente.

## Leituras da série Build without limits

As edições estão resumidas por seção em [`ai-sdlc/`](../ai-sdlc/README.md). Para este módulo, comece por:

- [#2 · Revisão de código em escala](../ai-sdlc/edicoes/02.md)
- [#3 · Revisão, verificação e decision models para evals](../ai-sdlc/edicoes/03.md)
- [#6 · Qualidade embutida no harness](../ai-sdlc/edicoes/06.md)
- [#7 · Verificação, software factories e arqueologia de código](../ai-sdlc/edicoes/07.md)
- [#8 · Contexto versionado, sandbox e FDEs internos](../ai-sdlc/edicoes/08.md)

## Projeto liberado

- [Sua bancada de engenharia agêntica](../projetos/00-bancada-de-engenharia-agentica/README.md)
- [Triagem de mensagens de clientes](../projetos/01-triagem-de-mensagens/README.md)

## Onde isso aparece no trabalho de FDE

Passos do fluxo (estudado no M10) que usam estes temas: [06 · Construir o protótipo](../fluxo/06-prototipo.md), [07 · Criar os evals](../fluxo/07-evals.md), [08 · Hillclimbing nos evals](../fluxo/08-hillclimbing.md)

## Minhas notas

_O que aprendi, dúvidas, o que quero aprofundar._
