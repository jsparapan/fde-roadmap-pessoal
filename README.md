# Meu roadmap de FDE

Repositório pessoal para fixar **um fluxo de trabalho de Forward Deployed Engineer** e saber, em cada etapa, o que preciso dominar, quais decisões aparecem e onde praticar.

- **Eixo:** os 13 passos que os FDEs da Anthropic usam para levar um agente da ideia à produção.
- **Conteúdo:** os 211 temas do [roadmap de FDE](https://github.com/amitshekhariitbhu/forward-deployed-engineer-roadmap), cada um com link e resumo, ligados aos passos em que são usados.
- **Caminhos:** pré-requisitos entre temas, árvores de decisão para o projeto e especializações de carreira.
- **Como construir:** os temas de AI SDLC da série [Build without limits](ai-sdlc/README.md) (Indicium AI), separados por edição e consolidados em 14 temas transversais.
- **Prática:** oito projetos encadeados (P0 a P7) para um cliente fictício, para fechar a lacuna entre estudar e implementar.

Versão visual e interativa: **[jsparapan.github.io/fde-roadmap-pessoal](https://jsparapan.github.io/fde-roadmap-pessoal/)** (ou abra [`docs/index.html`](docs/index.html) localmente).

## O fluxo

```mermaid
flowchart LR
  subgraph F0["Fase 1 · Priorizar"]
    P1["01 Priorizar o caso de uso"]
  end
  subgraph F1["Fase 2 · Descobrir e desenhar"]
    P2["02 Descobrir o caso de uso"]
    P3["03 Desenhar a arquitetura do agente"]
    P4["04 Desenhar a plataforma do agente"]
    P5["05 Desenhar os critérios de aceite"]
  end
  subgraph F2["Fase 3 · Construir, avaliar e provar em produção"]
    P6["06 Construir o protótipo"]
    P7["07 Criar os evals"]
    P8["08 Hillclimbing nos evals"]
    P9["09 Montar o ambiente de produção"]
    P10["10 Rodar em modo sombra"]
  end
  subgraph F3["Fase 4 · Go-live"]
    P11["11 Fechar a aprovação de go-live"]
  end
  subgraph F4["Fase 5 · Sustentar"]
    P12["12 Planejar o rollout"]
    P13["13 Manter o agente"]
  end
  P1 --> P2 --> P3 --> P4 --> P5 --> P6 --> P7 --> P8 --> P9 --> P10 --> P11 --> P12 --> P13
  P10 -. erros viram casos .-> P7
  P13 -. regressão e novos casos .-> P7
  click P1 "fluxo/01-priorizar.md"
  click P2 "fluxo/02-descobrir.md"
  click P3 "fluxo/03-arquitetura-do-agente.md"
  click P4 "fluxo/04-plataforma.md"
  click P5 "fluxo/05-criterios-de-aceite.md"
  click P6 "fluxo/06-prototipo.md"
  click P7 "fluxo/07-evals.md"
  click P8 "fluxo/08-hillclimbing.md"
  click P9 "fluxo/09-ambiente-de-producao.md"
  click P10 "fluxo/10-modo-sombra.md"
  click P11 "fluxo/11-go-live.md"
  click P12 "fluxo/12-rollout.md"
  click P13 "fluxo/13-manter.md"
```

## Como usar

| Quero... | Vá para |
|---|---|
| Saber em que etapa de um projeto estou e o que fazer | [`fluxo/`](fluxo/README.md) |
| Estudar um tema e ver de onde ele vem e para onde leva | [`temas/`](temas/README.md) |
| Decidir algo no meio de um projeto (RAG? fine-tuning? onde hospedar?) | [`caminhos/decisoes.md`](caminhos/decisoes.md) |
| Saber o que estudar antes do quê | [`caminhos/pre-requisitos.md`](caminhos/pre-requisitos.md) |
| Escolher uma especialização | [`caminhos/especializacoes.md`](caminhos/especializacoes.md) |
| Implementar algo | [`projetos/`](projetos/README.md) |
| Preencher um entregável (ARD, critérios de aceite, go/no-go) | [`templates/`](templates/README.md) |
| Construir com agentes de código (revisão, verificação, harness, software factories) | [`ai-sdlc/`](ai-sdlc/README.md) |
| Marcar o que já fiz | [`progresso.md`](progresso.md) |

## Meu ponto de partida

- 5 anos desenvolvendo software (principalmente PHP + MySQL; também APIs em Node, Java Spring e Python) e 3 anos como analytics engineer.
- Já estudei a [trilha de Engenharia de IA da Jornada de Dados](https://github.com/caio-moliveira/ai-engineer-roadmap): fundamentos de LLM, RAG, agentes com LangGraph, MCP, OCR, fine-tuning e modelos de decisão. Por isso 61 dos 211 temas do roadmap estão marcados como `visto` (estudados, não necessariamente dominados).
- **Lacuna principal:** nunca implementei de ponta a ponta. O que falta não é teoria, é prática e a parte "forward deployed": descoberta com o cliente, disciplina de evals, modo sombra, go-live e operação.
- Plano: P0 (bancada) e depois P1 → P5 em ordem; em seguida uma especialização (P6, P7 ou AI SDLC).

## Estrutura

```
fluxo/        13 passos do fluxo de trabalho (o eixo)
temas/        temas do roadmap de FDE por step (+ Step 15 AI SDLC), com links e resumos
caminhos/     pré-requisitos, decisões e especializações
ai-sdlc/      série Build without limits: 10 edições + temas transversais
projetos/     roteiro de implementação (P0–P7), uma pasta por projeto
templates/    ARD, critérios de aceite, go/no-go, runbook...
notas/        anotações livres
docs/         página visual interativa (GitHub Pages)
progresso.md  checklist geral
```

## Publicar no GitHub

```bash
cd fde-roadmap-pessoal
git init
git add .
git commit -m "Meu roadmap de FDE"
git branch -M main
git remote add origin https://github.com/jsparapan/fde-roadmap-pessoal.git
git push -u origin main
```

A página visual é publicada pelo GitHub Pages (*Settings → Pages*, branch `main`, pasta `/docs`) em https://jsparapan.github.io/fde-roadmap-pessoal/ e se atualiza a cada push. A linha `const REPO_URL` no script de `docs/index.html` já aponta para https://github.com/jsparapan/fde-roadmap-pessoal, para que os links "abrir em markdown" abram os arquivos no GitHub. O progresso marcado na página fica salvo só no navegador; o `progresso.md` é a versão versionada.

## Créditos

- Fluxo de 13 passos: [How Anthropic's FDEs turn ideas into AI agents](https://claude.com/resources/articles/how-anthropics-engineers-turn-ideas-into-ai-agents) (Abby Sticha, dez. 2026).
- Temas e links: [Forward Deployed Engineer Roadmap](https://github.com/amitshekhariitbhu/forward-deployed-engineer-roadmap), de Amit Shekhar / Outcome School (Apache-2.0). Os resumos em português são meus.
- Temas de AI SDLC: série [Build without limits](https://dev.to/indiciumai/build-without-limits-ai-sdlc-briefing-10-35me), de Ricardo Sueiras / Indicium AI (dev.to, out–dez 2026). Descrições em português minhas.
- Trilha estudada antes: [ai-engineer-roadmap](https://github.com/caio-moliveira/ai-engineer-roadmap).
