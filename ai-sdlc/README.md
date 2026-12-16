# AI SDLC: a série Build without limits

Dez edições de um boletim semanal (out–dez 2026) de Ricardo Sueiras, que lidera a transformação de SDLC na Indicium AI, sobre como construir, verificar e governar software com agentes. Cada edição tem as seções *Top of Mind*, *Must Reads*, *Watch This*, *Tools to Try Out* e *From the Field*; aqui elas aparecem traduzidas como Em destaque, Leituras, Assista, Ferramentas e Do campo.

## Faz sentido neste repositório?

Sim, mas como um **segundo eixo**, não como mais passos do fluxo:

- O **fluxo de 13 passos** responde *o que eu entrego ao cliente* (um agente em produção).
- O **AI SDLC** responde *como eu construo* (com agentes de código, rápido e com qualidade) e *como ajudo um cliente a transformar o próprio desenvolvimento*.

Os dois se cruzam em pontos específicos, listados abaixo. A série também conversa diretamente com a carreira de FDE: uma edição cita o caminho de FDE da Anthropic, outra descreve engenheiros que resolvem problemas virando FDEs internos, e a última recomenda o mesmo roadmap de FDE que já está aqui.

Ressalvas honestas: é um boletim de curadoria, não um curso. Muitas ferramentas citadas são experimentais ou de terceiros (o próprio autor avisa que o uso é por sua conta e risco). Por isso transformei as edições em **14 temas transversais** com resumo, pré-requisitos e onde praticar, e mantive o conteúdo de cada edição separado para consulta.

## O que mudou no repositório

- Novo [Step 15 · AI SDLC](../temas/15-ai-sdlc.md) em `temas/`, com os 14 temas transversais.
- Os temas entraram nos passos do fluxo onde fazem diferença (tabela abaixo).
- Nova especialização [Engenharia agêntica (AI SDLC)](../caminhos/especializacoes.md).
- Novo projeto [Sua bancada de engenharia agêntica](../projetos/00-bancada-de-engenharia-agentica/README.md), para fazer antes do P1; o P4 ganhou a etapa de arqueologia do legado e o P5 ganhou a medição do seu próprio AI SDLC.
- Uma aba **AI SDLC** na página visual.

## Temas transversais × edições

| Tema | [#1](edicoes/01.md) | [#2](edicoes/02.md) | [#3](edicoes/03.md) | [#4](edicoes/04.md) | [#5](edicoes/05.md) | [#6](edicoes/06.md) | [#7](edicoes/07.md) | [#8](edicoes/08.md) | [#9](edicoes/09.md) | [#10](edicoes/10.md) | O que já tínhamos antes |
|---|---|---|---|---|---|---|---|---|---|---|---|
| [Revisão de código na era agêntica](../temas/15-ai-sdlc.md#sdlc-revisao) | ● | ● | ● |  | ● |  |  | ● |  | ● | Só o tema Claude Code (Step 7); nada sobre revisar código gerado por agentes. |
| [Verificação do que o agente produz](../temas/15-ai-sdlc.md#sdlc-verificacao) |  | ● | ● |  |  |  | ● | ● |  |  | Evals do agente entregue (Passo 07), não do código que você escreve. |
| [Qualidade embutida no harness](../temas/15-ai-sdlc.md#sdlc-harness-qualidade) |  |  |  |  |  | ● | ● | ● |  | ● | Harness engineering (Step 7), apenas conceitual. |
| [Contexto para agentes de código](../temas/15-ai-sdlc.md#sdlc-contexto) |  |  |  | ● |  |  |  | ● | ● |  | Context engineering (Step 4), focado no prompt do agente entregue. |
| [Entender bases de código e legado](../temas/15-ai-sdlc.md#sdlc-conhecimento-codigo) | ● | ● | ● | ● |  |  | ● | ● |  |  | Nada. A descoberta (Passo 02) cobria o processo, não o código legado do cliente. |
| [Software factories](../temas/15-ai-sdlc.md#sdlc-fabrica) |  | ● | ● | ● | ● |  | ● | ● |  | ● | Plataforma compartilhada (Passo 04) e P5, sem o conceito de software factory. |
| [Medir o impacto real da IA](../temas/15-ai-sdlc.md#sdlc-medicao) |  |  | ● | ● | ● |  | ● |  | ● | ● | Linha de base e métricas do agente (Passos 02 e 13), não do time de engenharia. |
| [Developer experience, plataformas e portais](../temas/15-ai-sdlc.md#sdlc-devex) | ● |  |  |  | ● | ● |  |  |  | ● | Ausente. |
| [Segurança de agentes de código](../temas/15-ai-sdlc.md#sdlc-seguranca) |  |  |  |  | ● | ● |  | ● | ● | ● | Segurança do agente entregue (Step 9), não do agente de código rodando no seu ambiente ou no do cliente. |
| [Custo e tokens de agentes de código](../temas/15-ai-sdlc.md#sdlc-custo) |  | ● |  | ● |  | ● | ● |  |  |  | Custo de inferência do agente entregue (Step 10). |
| [Skills, mods e plugins](../temas/15-ai-sdlc.md#sdlc-skills-mods) | ● |  | ● | ● |  |  |  |  | ● | ● | Agent skills (Step 6) como peça do agente entregue. |
| [Spec-driven development e planos](../temas/15-ai-sdlc.md#sdlc-sdd) |  |  |  |  |  |  | ● |  | ● |  | ARD e critérios de aceite, sem ligação com o agente de código. |
| [Sessões paralelas e controle de versão](../temas/15-ai-sdlc.md#sdlc-paralelismo) | ● | ● |  |  |  | ● |  |  |  |  | Ausente. |
| [Pessoas, papéis e adoção](../temas/15-ai-sdlc.md#sdlc-pessoas) | ● |  |  |  |  |  | ● | ● |  | ● | Gestão da mudança no rollout (Passo 12). |

## Onde cada tema entra no fluxo

| Passo | Essencial | Para aprofundar |
|---|---|---|
| [01 · Priorizar o caso de uso](../fluxo/01-priorizar.md) | — | [Developer experience, plataformas e portais](../temas/15-ai-sdlc.md#sdlc-devex), [Medir o impacto real da IA](../temas/15-ai-sdlc.md#sdlc-medicao) |
| [02 · Descobrir o caso de uso](../fluxo/02-descobrir.md) | [Entender bases de código e legado](../temas/15-ai-sdlc.md#sdlc-conhecimento-codigo) | [Contexto para agentes de código](../temas/15-ai-sdlc.md#sdlc-contexto) |
| [03 · Desenhar a arquitetura do agente](../fluxo/03-arquitetura-do-agente.md) | — | [Spec-driven development e planos](../temas/15-ai-sdlc.md#sdlc-sdd) |
| [04 · Desenhar a plataforma do agente](../fluxo/04-plataforma.md) | [Segurança de agentes de código](../temas/15-ai-sdlc.md#sdlc-seguranca) | [Developer experience, plataformas e portais](../temas/15-ai-sdlc.md#sdlc-devex), [Software factories](../temas/15-ai-sdlc.md#sdlc-fabrica) |
| [05 · Desenhar os critérios de aceite](../fluxo/05-criterios-de-aceite.md) | — | [Verificação do que o agente produz](../temas/15-ai-sdlc.md#sdlc-verificacao), [Spec-driven development e planos](../temas/15-ai-sdlc.md#sdlc-sdd) |
| [06 · Construir o protótipo](../fluxo/06-prototipo.md) | [Qualidade embutida no harness](../temas/15-ai-sdlc.md#sdlc-harness-qualidade), [Skills, mods e plugins](../temas/15-ai-sdlc.md#sdlc-skills-mods) | [Sessões paralelas e controle de versão](../temas/15-ai-sdlc.md#sdlc-paralelismo), [Contexto para agentes de código](../temas/15-ai-sdlc.md#sdlc-contexto) |
| [07 · Criar os evals](../fluxo/07-evals.md) | [Verificação do que o agente produz](../temas/15-ai-sdlc.md#sdlc-verificacao) | — |
| [08 · Hillclimbing nos evals](../fluxo/08-hillclimbing.md) | [Revisão de código na era agêntica](../temas/15-ai-sdlc.md#sdlc-revisao) | [Custo e tokens de agentes de código](../temas/15-ai-sdlc.md#sdlc-custo) |
| [09 · Montar o ambiente de produção](../fluxo/09-ambiente-de-producao.md) | [Segurança de agentes de código](../temas/15-ai-sdlc.md#sdlc-seguranca) | [Revisão de código na era agêntica](../temas/15-ai-sdlc.md#sdlc-revisao) |
| [10 · Rodar em modo sombra](../fluxo/10-modo-sombra.md) | — | [Custo e tokens de agentes de código](../temas/15-ai-sdlc.md#sdlc-custo), [Medir o impacto real da IA](../temas/15-ai-sdlc.md#sdlc-medicao) |
| [11 · Fechar a aprovação de go-live](../fluxo/11-go-live.md) | — | [Medir o impacto real da IA](../temas/15-ai-sdlc.md#sdlc-medicao) |
| [12 · Planejar o rollout](../fluxo/12-rollout.md) | — | [Pessoas, papéis e adoção](../temas/15-ai-sdlc.md#sdlc-pessoas) |
| [13 · Manter o agente](../fluxo/13-manter.md) | [Medir o impacto real da IA](../temas/15-ai-sdlc.md#sdlc-medicao) | [Software factories](../temas/15-ai-sdlc.md#sdlc-fabrica), [Custo e tokens de agentes de código](../temas/15-ai-sdlc.md#sdlc-custo) |

## Edições

| # | Data | Foco | Temas |
|---|---|---|---|
| [1](edicoes/01.md) | 12 out 2026 | Skills de agentes e o gargalo de PRs | Skills, mods e plugins, Revisão de código na era agêntica, Sessões paralelas e controle de versão, Developer experience, plataformas e portais, Entender bases de código e legado, Pessoas, papéis e adoção |
| [2](edicoes/02.md) | 19 out 2026 | Revisão de código em escala | Revisão de código na era agêntica, Verificação do que o agente produz, Custo e tokens de agentes de código, Software factories, Sessões paralelas e controle de versão, Entender bases de código e legado |
| [3](edicoes/03.md) | 26 out 2026 | Revisão, verificação e decision models para evals | Revisão de código na era agêntica, Verificação do que o agente produz, Software factories, Entender bases de código e legado, Skills, mods e plugins, Medir o impacto real da IA |
| [4](edicoes/04.md) | 2 nov 2026 | Medição e custo de tokens | Medir o impacto real da IA, Contexto para agentes de código, Custo e tokens de agentes de código, Software factories, Skills, mods e plugins, Entender bases de código e legado |
| [5](edicoes/05.md) | 9 nov 2026 | Portais de desenvolvedor e DevEx | Developer experience, plataformas e portais, Medir o impacto real da IA, Revisão de código na era agêntica, Segurança de agentes de código, Software factories |
| [6](edicoes/06.md) | 16 nov 2026 | Qualidade embutida no harness | Qualidade embutida no harness, Custo e tokens de agentes de código, Developer experience, plataformas e portais, Segurança de agentes de código, Sessões paralelas e controle de versão |
| [7](edicoes/07.md) | 23 nov 2026 | Verificação, software factories e arqueologia de código | Verificação do que o agente produz, Software factories, Medir o impacto real da IA, Spec-driven development e planos, Custo e tokens de agentes de código, Qualidade embutida no harness, Entender bases de código e legado, Pessoas, papéis e adoção |
| [8](edicoes/08.md) | 30 nov 2026 | Contexto versionado, sandbox e FDEs internos | Contexto para agentes de código, Segurança de agentes de código, Software factories, Qualidade embutida no harness, Revisão de código na era agêntica, Verificação do que o agente produz, Pessoas, papéis e adoção, Entender bases de código e legado |
| [9](edicoes/09.md) | 7 dez 2026 | Criptografia pós-quântica e artefatos de spec-driven development | Segurança de agentes de código, Contexto para agentes de código, Medir o impacto real da IA, Spec-driven development e planos, Skills, mods e plugins |
| [10](edicoes/10.md) | 14 dez 2026 | Retrospectiva de 2026 e software factories | Software factories, Segurança de agentes de código, Medir o impacto real da IA, Developer experience, plataformas e portais, Revisão de código na era agêntica, Qualidade embutida no harness, Skills, mods e plugins, Pessoas, papéis e adoção |

As descrições dos itens são minhas, em português. Links individuais aparecem só onde o post trazia o endereço; para os demais, abra a edição original.
