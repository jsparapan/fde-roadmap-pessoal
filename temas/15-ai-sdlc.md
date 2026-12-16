# Step 15 · AI SDLC: construir com agentes (Build without limits)

**Por que importa para o FDE:** Não está no roadmap original. Vem da série Build without limits (Indicium AI): como você mesmo constrói, verifica e governa software com agentes de código. O FDE entrega em dias por dominar isso.

[← Todos os temas](README.md) · [Fluxo de trabalho](../fluxo/README.md)

<a id="sdlc-revisao"></a>
### Revisão de código na era agêntica

[Ler](https://dev.to/indiciumai/build-without-limits-sdlc-briefing-edition-1-3m3o)

Quando gerar código fica barato, revisar vira o gargalo. PRs menores, revisores agênticos que exigem evidência e revisão agendada do repositório. Para o FDE: Você vai entregar protótipos em dias com agentes de código; precisa revisar rápido sem deixar passar erro no código do cliente.

- **Onde estudar:** [M4 · Construir com agentes de código (AI SDLC)](../estudo/M04-construir-com-agentes-de-codigo.md) (essencial)
- **Aparece nas edições:** [#1](../ai-sdlc/edicoes/01.md), [#2](../ai-sdlc/edicoes/02.md), [#3](../ai-sdlc/edicoes/03.md), [#5](../ai-sdlc/edicoes/05.md), [#8](../ai-sdlc/edicoes/08.md), [#10](../ai-sdlc/edicoes/10.md) · O que já tínhamos antes: Só o tema Claude Code (Step 7); nada sobre revisar código gerado por agentes.
- **Pré-requisitos:** [Claude code](07-engenharia-agentica.md#claude-code)
- **Desbloqueia:** [Software factories](15-ai-sdlc.md#sdlc-fabrica)
- **Usado no fluxo:** [08 · Hillclimbing nos evals](../fluxo/08-hillclimbing.md) (essencial), [09 · Montar o ambiente de produção](../fluxo/09-ambiente-de-producao.md) (aprofundar)
- **Pratique em:** [Sua bancada de engenharia agêntica](../projetos/00-bancada-de-engenharia-agentica/README.md), [Agente de análise de reembolso (fluxo completo)](../projetos/04-agente-de-reembolso/README.md)

<a id="sdlc-verificacao"></a>
### Verificação do que o agente produz

[Ler](https://dev.to/indiciumai/build-without-limits-sdlc-briefing-2-2c7p)

Testes baseados em propriedades, testes diferenciais e verificação formal como formas de checar código gerado sem ler cada linha. Para o FDE: É o mesmo raciocínio dos evals do Passo 07, aplicado ao código que você escreve com agentes.

- **Onde estudar:** [M4 · Construir com agentes de código (AI SDLC)](../estudo/M04-construir-com-agentes-de-codigo.md) (essencial)
- **Aparece nas edições:** [#2](../ai-sdlc/edicoes/02.md), [#3](../ai-sdlc/edicoes/03.md), [#7](../ai-sdlc/edicoes/07.md), [#8](../ai-sdlc/edicoes/08.md) · O que já tínhamos antes: Evals do agente entregue (Passo 07), não do código que você escreve.
- **Pré-requisitos:** [LLM evaluation](08-avaliacao-e-observabilidade.md#llm-evaluation)
- **Desbloqueia:** [Qualidade embutida no harness](15-ai-sdlc.md#sdlc-harness-qualidade)
- **Usado no fluxo:** [05 · Desenhar os critérios de aceite](../fluxo/05-criterios-de-aceite.md) (aprofundar), [07 · Criar os evals](../fluxo/07-evals.md) (essencial)
- **Pratique em:** [Sua bancada de engenharia agêntica](../projetos/00-bancada-de-engenharia-agentica/README.md)

<a id="sdlc-harness-qualidade"></a>
### Qualidade embutida no harness

[Ler](https://dev.to/indiciumai/build-without-limits-sdlc-briefing-6-5ekm)

Colocar testes, verificações e travas no ambiente do agente de código (e impedir que ele afrouxe testes), em vez de depender só da revisão. Para o FDE: Seu harness de desenvolvimento define a velocidade e a confiabilidade com que você entrega no cliente.

- **Onde estudar:** [M4 · Construir com agentes de código (AI SDLC)](../estudo/M04-construir-com-agentes-de-codigo.md) (essencial)
- **Aparece nas edições:** [#6](../ai-sdlc/edicoes/06.md), [#7](../ai-sdlc/edicoes/07.md), [#8](../ai-sdlc/edicoes/08.md), [#10](../ai-sdlc/edicoes/10.md) · O que já tínhamos antes: Harness engineering (Step 7), apenas conceitual.
- **Pré-requisitos:** [Harness](07-engenharia-agentica.md#harness), [Verificação do que o agente produz](15-ai-sdlc.md#sdlc-verificacao)
- **Desbloqueia:** [Software factories](15-ai-sdlc.md#sdlc-fabrica)
- **Usado no fluxo:** [06 · Construir o protótipo](../fluxo/06-prototipo.md) (essencial)
- **Pratique em:** [Sua bancada de engenharia agêntica](../projetos/00-bancada-de-engenharia-agentica/README.md)

<a id="sdlc-contexto"></a>
### Contexto para agentes de código

[Ler](https://dev.to/indiciumai/build-without-limits-sdlc-briefing-4-lnf)

Montar e versionar o contexto que o agente usa (código, docs, decisões), incluindo o que mora fora do repositório e não tem versão. Para o FDE: Ligado ao context engineering do roadmap; no cliente, boa parte do contexto está em wikis e ferramentas, não no Git.

- **Onde estudar:** [M4 · Construir com agentes de código (AI SDLC)](../estudo/M04-construir-com-agentes-de-codigo.md) (essencial)
- **Aparece nas edições:** [#4](../ai-sdlc/edicoes/04.md), [#8](../ai-sdlc/edicoes/08.md), [#9](../ai-sdlc/edicoes/09.md) · O que já tínhamos antes: Context engineering (Step 4), focado no prompt do agente entregue.
- **Pré-requisitos:** [Context engineering](04-prompt-e-contexto.md#context-engineering)
- **Usado no fluxo:** [02 · Descobrir o caso de uso](../fluxo/02-descobrir.md) (aprofundar), [06 · Construir o protótipo](../fluxo/06-prototipo.md) (aprofundar)
- **Pratique em:** [Sua bancada de engenharia agêntica](../projetos/00-bancada-de-engenharia-agentica/README.md)

<a id="sdlc-conhecimento-codigo"></a>
### Entender bases de código e legado

[Ler](https://dev.to/indiciumai/build-without-limits-sdlc-briefing-edition-1-3m3o)

Grafos de código, busca semântica entre repositórios, mapas interativos e arqueologia de sistemas antigos para dar base ao agente. Para o FDE: No Passo 02 você precisa entender sistemas do cliente rápido, muitas vezes legados sem documentação.

- **Onde estudar:** [M4 · Construir com agentes de código (AI SDLC)](../estudo/M04-construir-com-agentes-de-codigo.md) (complementar)
- **Aparece nas edições:** [#1](../ai-sdlc/edicoes/01.md), [#2](../ai-sdlc/edicoes/02.md), [#3](../ai-sdlc/edicoes/03.md), [#4](../ai-sdlc/edicoes/04.md), [#7](../ai-sdlc/edicoes/07.md), [#8](../ai-sdlc/edicoes/08.md) · O que já tínhamos antes: Nada. A descoberta (Passo 02) cobria o processo, não o código legado do cliente.
- **Pré-requisitos:** [MCP](06-agentes-e-ferramentas.md#mcp), [Semantic search](05-rag.md#semantic-search)
- **Usado no fluxo:** [02 · Descobrir o caso de uso](../fluxo/02-descobrir.md) (essencial)
- **Pratique em:** [Agente de análise de reembolso (fluxo completo)](../projetos/04-agente-de-reembolso/README.md)

<a id="sdlc-fabrica"></a>
### Software factories

[Ler](https://dev.to/indiciumai/build-without-limits-sdlc-briefing-2-2c7p)

Pipelines em que agentes planejam, constroem, revisam e entregam software de forma contínua, com um ciclo externo que mede e melhora a própria fábrica. Para o FDE: É para onde muitos clientes estão indo; a plataforma compartilhada do Passo 04 é parente direta disso.

- **Onde estudar:** [Especialização: Engenharia agêntica (AI SDLC)](../caminhos/especializacoes.md#aisdlc)
- **Aparece nas edições:** [#2](../ai-sdlc/edicoes/02.md), [#3](../ai-sdlc/edicoes/03.md), [#4](../ai-sdlc/edicoes/04.md), [#5](../ai-sdlc/edicoes/05.md), [#7](../ai-sdlc/edicoes/07.md), [#8](../ai-sdlc/edicoes/08.md), [#10](../ai-sdlc/edicoes/10.md) · O que já tínhamos antes: Plataforma compartilhada (Passo 04) e P5, sem o conceito de software factory.
- **Pré-requisitos:** [Qualidade embutida no harness](15-ai-sdlc.md#sdlc-harness-qualidade), [Revisão de código na era agêntica](15-ai-sdlc.md#sdlc-revisao)
- **Usado no fluxo:** [04 · Desenhar a plataforma do agente](../fluxo/04-plataforma.md) (aprofundar), [13 · Manter o agente](../fluxo/13-manter.md) (aprofundar)
- **Pratique em:** [Produção e operação da plataforma Aurora](../projetos/05-producao-e-operacao/README.md)

<a id="sdlc-medicao"></a>
### Medir o impacto real da IA

[Ler](https://dev.to/indiciumai/build-without-limits-sdlc-briefing-3-6a9)

DORA, métricas de produtividade como insumo ligado a valor de negócio, lei de Goodhart e a constatação de que mais agentes não aceleram a entrega por si só. Para o FDE: Ligado à linha de base do Passo 02 e às métricas do Passo 13: o cliente vai perguntar "quanto melhorou?".

- **Onde estudar:** [Especialização: Engenharia agêntica (AI SDLC)](../caminhos/especializacoes.md#aisdlc)
- **Aparece nas edições:** [#3](../ai-sdlc/edicoes/03.md), [#4](../ai-sdlc/edicoes/04.md), [#5](../ai-sdlc/edicoes/05.md), [#7](../ai-sdlc/edicoes/07.md), [#9](../ai-sdlc/edicoes/09.md), [#10](../ai-sdlc/edicoes/10.md) · O que já tínhamos antes: Linha de base e métricas do agente (Passos 02 e 13), não do time de engenharia.
- **Pré-requisitos:** [LLM evaluation](08-avaliacao-e-observabilidade.md#llm-evaluation)
- **Usado no fluxo:** [01 · Priorizar o caso de uso](../fluxo/01-priorizar.md) (aprofundar), [10 · Rodar em modo sombra](../fluxo/10-modo-sombra.md) (aprofundar), [11 · Fechar a aprovação de go-live](../fluxo/11-go-live.md) (aprofundar), [13 · Manter o agente](../fluxo/13-manter.md) (essencial)
- **Pratique em:** [Produção e operação da plataforma Aurora](../projetos/05-producao-e-operacao/README.md)

<a id="sdlc-devex"></a>
### Developer experience, plataformas e portais

[Ler](https://dev.to/indiciumai/build-without-limits-sdlc-briefing-edition-1-3m3o)

DevEx como fundação: quem investiu nela colhe mais com agentes. Portais de desenvolvedor com caminhos padrão para soluções agênticas, inclusive para citizen developers. Para o FDE: Explica por que alguns clientes avançam rápido e outros travam; entra na prontidão do Passo 01.

- **Onde estudar:** [Especialização: Engenharia agêntica (AI SDLC)](../caminhos/especializacoes.md#aisdlc)
- **Aparece nas edições:** [#1](../ai-sdlc/edicoes/01.md), [#5](../ai-sdlc/edicoes/05.md), [#6](../ai-sdlc/edicoes/06.md), [#10](../ai-sdlc/edicoes/10.md) · O que já tínhamos antes: Ausente.
- **Usado no fluxo:** [01 · Priorizar o caso de uso](../fluxo/01-priorizar.md) (aprofundar), [04 · Desenhar a plataforma do agente](../fluxo/04-plataforma.md) (aprofundar)

<a id="sdlc-seguranca"></a>
### Segurança de agentes de código

[Ler](https://dev.to/indiciumai/build-without-limits-sdlc-briefing-5-1hnp)

Sandboxes, políticas, credenciais de curta duração, guias de segurança para agentes de código e planejamento pós-quântico. Para o FDE: Times de segurança do cliente vão perguntar como você roda agentes no ambiente deles.

- **Onde estudar:** [M4 · Construir com agentes de código (AI SDLC)](../estudo/M04-construir-com-agentes-de-codigo.md) (complementar)
- **Aparece nas edições:** [#5](../ai-sdlc/edicoes/05.md), [#6](../ai-sdlc/edicoes/06.md), [#8](../ai-sdlc/edicoes/08.md), [#9](../ai-sdlc/edicoes/09.md), [#10](../ai-sdlc/edicoes/10.md) · O que já tínhamos antes: Segurança do agente entregue (Step 9), não do agente de código rodando no seu ambiente ou no do cliente.
- **Pré-requisitos:** [Agent security](09-seguranca-e-confianca.md#agent-security)
- **Usado no fluxo:** [04 · Desenhar a plataforma do agente](../fluxo/04-plataforma.md) (essencial), [09 · Montar o ambiente de produção](../fluxo/09-ambiente-de-producao.md) (essencial)
- **Pratique em:** [Sua bancada de engenharia agêntica](../projetos/00-bancada-de-engenharia-agentica/README.md)

<a id="sdlc-custo"></a>
### Custo e tokens de agentes de código

[Ler](https://dev.to/indiciumai/build-without-limits-sdlc-briefing-2-2c7p)

Onde o custo de um harness realmente está (reler contexto, chamadas de ferramenta, buscas em arquivos) e ferramentas para cortar tokens. Para o FDE: Mesmo raciocínio de custo por caso do Passo 10, aplicado ao seu próprio trabalho.

- **Onde estudar:** [M4 · Construir com agentes de código (AI SDLC)](../estudo/M04-construir-com-agentes-de-codigo.md) (complementar)
- **Aparece nas edições:** [#2](../ai-sdlc/edicoes/02.md), [#4](../ai-sdlc/edicoes/04.md), [#6](../ai-sdlc/edicoes/06.md), [#7](../ai-sdlc/edicoes/07.md) · O que já tínhamos antes: Custo de inferência do agente entregue (Step 10).
- **Pré-requisitos:** [Prompt caching](04-prompt-e-contexto.md#prompt-caching)
- **Usado no fluxo:** [08 · Hillclimbing nos evals](../fluxo/08-hillclimbing.md) (aprofundar), [10 · Rodar em modo sombra](../fluxo/10-modo-sombra.md) (aprofundar), [13 · Manter o agente](../fluxo/13-manter.md) (aprofundar)
- **Pratique em:** [Sua bancada de engenharia agêntica](../projetos/00-bancada-de-engenharia-agentica/README.md), [Produção e operação da plataforma Aurora](../projetos/05-producao-e-operacao/README.md)

<a id="sdlc-skills-mods"></a>
### Skills, mods e plugins

[Ler](https://dev.to/indiciumai/build-without-limits-sdlc-briefing-edition-1-3m3o)

Empacotar workflows reutilizáveis para agentes de código: skills, mods e plugins, e o ecossistema de registros e coleções. Para o FDE: Skills também são peças do agente que você entrega (Passo 06); saber construí-las serve aos dois lados.

- **Onde estudar:** [M4 · Construir com agentes de código (AI SDLC)](../estudo/M04-construir-com-agentes-de-codigo.md) (essencial)
- **Aparece nas edições:** [#1](../ai-sdlc/edicoes/01.md), [#3](../ai-sdlc/edicoes/03.md), [#4](../ai-sdlc/edicoes/04.md), [#9](../ai-sdlc/edicoes/09.md), [#10](../ai-sdlc/edicoes/10.md) · O que já tínhamos antes: Agent skills (Step 6) como peça do agente entregue.
- **Pré-requisitos:** [Agent skills](06-agentes-e-ferramentas.md#agent-skills)
- **Usado no fluxo:** [06 · Construir o protótipo](../fluxo/06-prototipo.md) (essencial)
- **Pratique em:** [Sua bancada de engenharia agêntica](../projetos/00-bancada-de-engenharia-agentica/README.md)

<a id="sdlc-sdd"></a>
### Spec-driven development e planos

[Ler](https://dev.to/indiciumai/build-without-limits-sdlc-briefing-7-2853)

Specs, planos e critérios de aceite como entrada para o agente; o problema de onde esses artefatos moram quando o produto usa outras ferramentas. Para o FDE: O ARD e os critérios de aceite do fluxo são exatamente esse tipo de artefato.

- **Onde estudar:** [M4 · Construir com agentes de código (AI SDLC)](../estudo/M04-construir-com-agentes-de-codigo.md) (complementar)
- **Aparece nas edições:** [#7](../ai-sdlc/edicoes/07.md), [#9](../ai-sdlc/edicoes/09.md) · O que já tínhamos antes: ARD e critérios de aceite, sem ligação com o agente de código.
- **Pré-requisitos:** [Plan execute](06-agentes-e-ferramentas.md#plan-execute)
- **Usado no fluxo:** [03 · Desenhar a arquitetura do agente](../fluxo/03-arquitetura-do-agente.md) (aprofundar), [05 · Desenhar os critérios de aceite](../fluxo/05-criterios-de-aceite.md) (aprofundar)

<a id="sdlc-paralelismo"></a>
### Sessões paralelas e controle de versão

[Ler](https://dev.to/indiciumai/build-without-limits-sdlc-briefing-edition-1-3m3o)

Rodar vários agentes no mesmo repositório (worktrees), controle de versão na velocidade dos agentes e desenvolvimento multiplayer. Para o FDE: Acelera protótipos quando você trabalha em várias frentes do mesmo cliente.

- **Onde estudar:** [M4 · Construir com agentes de código (AI SDLC)](../estudo/M04-construir-com-agentes-de-codigo.md) (complementar)
- **Aparece nas edições:** [#1](../ai-sdlc/edicoes/01.md), [#2](../ai-sdlc/edicoes/02.md), [#6](../ai-sdlc/edicoes/06.md) · O que já tínhamos antes: Ausente.
- **Pré-requisitos:** [Claude code](07-engenharia-agentica.md#claude-code)
- **Usado no fluxo:** [06 · Construir o protótipo](../fluxo/06-prototipo.md) (aprofundar)
- **Pratique em:** [Sua bancada de engenharia agêntica](../projetos/00-bancada-de-engenharia-agentica/README.md)

<a id="sdlc-pessoas"></a>
### Pessoas, papéis e adoção

[Ler](https://dev.to/indiciumai/build-without-limits-sdlc-briefing-edition-1-3m3o)

Remuneração por habilidades de IA, motivação, novos papéis (inclusive FDE interno), lei de Conway e efeitos sobre open source. Para o FDE: Gestão da mudança do Passo 12 e o seu próprio posicionamento de carreira.

- **Onde estudar:** [Especialização: Engenharia agêntica (AI SDLC)](../caminhos/especializacoes.md#aisdlc)
- **Aparece nas edições:** [#1](../ai-sdlc/edicoes/01.md), [#7](../ai-sdlc/edicoes/07.md), [#8](../ai-sdlc/edicoes/08.md), [#10](../ai-sdlc/edicoes/10.md) · O que já tínhamos antes: Gestão da mudança no rollout (Passo 12).
- **Usado no fluxo:** [12 · Planejar o rollout](../fluxo/12-rollout.md) (aprofundar)
