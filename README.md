# Meu roadmap de FDE

Repositório pessoal para estudar para Forward Deployed Engineer: o que estudar, em que ordem, como praticar e, no fim, como tudo se junta no fluxo de trabalho de um FDE.

**Site:** [jsparapan.github.io/fde-roadmap-pessoal](https://jsparapan.github.io/fde-roadmap-pessoal/) (ou abra [`docs/index.html`](docs/index.html) localmente).

## Comece aqui

1. Abra o [**plano de estudo**](estudo/README.md) e vá para o [M0 · Ponto de partida](estudo/M00-ponto-de-partida.md).
2. Em cada módulo: leia os temas essenciais, explique-os em `notas/`, faça o exercício e a autoavaliação.
3. Quando um módulo liberar um projeto, decida se faz agora. O [P0](projetos/00-bancada-de-engenharia-agentica/README.md) sai no M4.
4. Marque o avanço em [`progresso.md`](progresso.md) e faça commit.

## O caminho

| Etapa | O que é | Onde |
|---|---|---|
| 1. Módulos M0 a M9 | 10 módulos em sequência: LLMs, prompt, avaliação, agentes de código, agentes e MCP, RAG, segurança, modelos e custo, produção | [`estudo/`](estudo/README.md) |
| 2. Projetos | Oito projetos práticos (P0 a P7) para um cliente fictício, liberados pelos módulos | [`projetos/`](projetos/README.md) |
| 3. AI SDLC | Construir com agentes de código; estudado no M4, com as 10 edições da série Build without limits | [`ai-sdlc/`](ai-sdlc/README.md) |
| 4. Especializações | Dados, avaliação, segurança, infra, AI SDLC, customização, voz e ML clássico | [`caminhos/especializacoes.md`](caminhos/especializacoes.md) |
| 5. Fechamento (M10) | O fluxo de 13 passos de um FDE, templates, decisões e entrevistas | [`fluxo/`](fluxo/README.md) |

Referência para consulta a qualquer momento: [`temas/`](temas/README.md) (todos os 225 temas), [`caminhos/pre-requisitos.md`](caminhos/pre-requisitos.md) e [`caminhos/decisoes.md`](caminhos/decisoes.md).

## Meu ponto de partida

- 5 anos desenvolvendo software (principalmente PHP + MySQL; também APIs em Node, Java Spring e Python) e 3 anos como analytics engineer.
- Já estudei a [trilha de Engenharia de IA da Jornada de Dados](https://github.com/caio-moliveira/ai-engineer-roadmap). Por isso 61 temas estão marcados como `visto` (estudados, não necessariamente dominados).
- Lacuna principal: nunca implementei de ponta a ponta. Os exercícios e projetos existem para isso.

## Estrutura

```
estudo/       plano de estudo: módulos M0–M10 (comece aqui)
projetos/     projetos práticos P0–P7
ai-sdlc/      série Build without limits: 10 edições + temas
caminhos/     especializações, pré-requisitos e decisões
fluxo/        fechamento: os 13 passos do fluxo do FDE
temas/        referência: todos os temas por step do roadmap
templates/    ARD, critérios de aceite, go/no-go, runbook...
aurora_kit/   pacote Python compartilhado pelos projetos
notas/        suas anotações
docs/         site (GitHub Pages)
progresso.md  checklist geral
```

## Publicar no GitHub

O site é publicado pelo GitHub Pages (*Settings → Pages*, branch `main`, pasta `/docs`) em https://jsparapan.github.io/fde-roadmap-pessoal/ e se atualiza a cada push. O progresso marcado no site fica salvo só no navegador; o `progresso.md` é a versão versionada.

## Créditos

- Fluxo de 13 passos: [How Anthropic's FDEs turn ideas into AI agents](https://claude.com/resources/articles/how-anthropics-engineers-turn-ideas-into-ai-agents) (Abby Sticha, dez. 2026).
- Temas e links: [Forward Deployed Engineer Roadmap](https://github.com/amitshekhariitbhu/forward-deployed-engineer-roadmap), de Amit Shekhar / Outcome School (Apache-2.0). Os resumos em português são meus.
- Temas de AI SDLC: série [Build without limits](https://dev.to/indiciumai/build-without-limits-ai-sdlc-briefing-10-35me), de Ricardo Sueiras / Indicium AI (dev.to, out–dez 2026).
- Trilha estudada antes: [ai-engineer-roadmap](https://github.com/caio-moliveira/ai-engineer-roadmap).
