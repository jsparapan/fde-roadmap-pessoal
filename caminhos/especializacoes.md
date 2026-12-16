# Caminhos: especializações

Todo FDE precisa do núcleo. Depois, vale escolher uma ou duas especializações para ter profundidade em algo que clientes pedem muito.

```mermaid
flowchart LR
  N["Núcleo FDE: fluxo de 13 passos + P1 a P5"]
  N --> dados["Dados e retrieval"]
  N --> avaliacao["Avaliação e qualidade"]
  N --> infra["Plataforma e inferência"]
  N --> seguranca["Segurança e confiança"]
  N --> customizacao["Customização de modelos"]
  N --> voz["Agentes de voz"]
  N --> aisdlc["Engenharia agêntica (AI SDLC)"]
```

## Núcleo FDE (todo mundo)

O mínimo para conduzir um caso do Passo 01 ao 13. Faça antes de escolher especialização.

**Steps do roadmap:** [0 · Essenciais: as seis palavras](../temas/00-essenciais.md), [4 · Prompt engineering e context engineering](../temas/04-prompt-e-contexto.md), [6 · Agentes e integração de ferramentas](../temas/06-agentes-e-ferramentas.md), [8 · Avaliação e observabilidade](../temas/08-avaliacao-e-observabilidade.md)

**Projetos:** [Triagem de mensagens de clientes](../projetos/01-triagem-de-mensagens/README.md), [Analista de dados conversacional (text-to-SQL + MCP)](../projetos/02-analista-de-dados-conversacional/README.md), [Assistente de políticas com RAG](../projetos/03-assistente-de-politicas-rag/README.md), [Agente de análise de reembolso (fluxo completo)](../projetos/04-agente-de-reembolso/README.md), [Produção e operação da plataforma Aurora](../projetos/05-producao-e-operacao/README.md)

## Dados e retrieval

Sua vantagem natural como analytics engineer: text-to-SQL, camada semântica, busca híbrida e GraphRAG. Muito pedido em clientes com data warehouse.

**Steps do roadmap:** [5 · RAG sobre os dados do cliente](../temas/05-rag.md)

**Temas-chave:** [Text-to-SQL](../temas/05-rag.md#text-to-sql), [GraphRAG](../temas/05-rag.md#graphrag), [Hybrid search](../temas/05-rag.md#hybrid-search), [RAG evaluation](../temas/08-avaliacao-e-observabilidade.md#rag-evaluation)

**Projetos:** [Analista de dados conversacional (text-to-SQL + MCP)](../projetos/02-analista-de-dados-conversacional/README.md), [Assistente de políticas com RAG](../projetos/03-assistente-de-politicas-rag/README.md)

## Avaliação e qualidade

Quem domina evals decide quando o agente vai para produção. Golden datasets, corretores, drift e modo sombra.

**Steps do roadmap:** [8 · Avaliação e observabilidade](../temas/08-avaliacao-e-observabilidade.md)

**Temas-chave:** [LLM as judge](../temas/08-avaliacao-e-observabilidade.md#llm-as-judge), [Agent evaluation](../temas/08-avaliacao-e-observabilidade.md#agent-evaluation), [Drift](../temas/08-avaliacao-e-observabilidade.md#drift), [Shadow deployment](../temas/12-system-design-e-infra.md#shadow-deployment)

**Projetos:** [Triagem de mensagens de clientes](../projetos/01-triagem-de-mensagens/README.md), [Agente de análise de reembolso (fluxo completo)](../projetos/04-agente-de-reembolso/README.md)

## Plataforma e inferência

Para clientes que hospedam modelos ou têm restrição de dados: serving, gateway, GPU, otimização de inferência.

**Steps do roadmap:** [10 · Latência e custo em produção](../temas/10-latencia-e-custo.md), [12 · System design e infraestrutura](../temas/12-system-design-e-infra.md)

**Projetos:** [Produção e operação da plataforma Aurora](../projetos/05-producao-e-operacao/README.md), [Especialização: destilar a triagem num modelo pequeno](../projetos/07-especializacao-destilacao/README.md)

## Segurança e confiança

Prompt injection, sandbox, menor privilégio, guardrails. Essencial em bancos, saúde e governo.

**Steps do roadmap:** [9 · Segurança e confiança](../temas/09-seguranca-e-confianca.md)

**Projetos:** [Analista de dados conversacional (text-to-SQL + MCP)](../projetos/02-analista-de-dados-conversacional/README.md), [Agente de análise de reembolso (fluxo completo)](../projetos/04-agente-de-reembolso/README.md)

## Customização de modelos

Fine-tuning, LoRA e destilação para cortar custo em alto volume ou fixar comportamento.

**Steps do roadmap:** [11 · Fine-tuning e customização de modelos](../temas/11-fine-tuning.md)

**Projetos:** [Especialização: destilar a triagem num modelo pequeno](../projetos/07-especializacao-destilacao/README.md)

## Agentes de voz

Suporte, vendas e agendamento por telefone. Latência, turnos e telefonia.

**Steps do roadmap:** [13 · Caso real: agente de voz em tempo real](../temas/13-agente-de-voz.md)

**Projetos:** [Especialização: agente de voz "Onde está meu pedido?"](../projetos/06-especializacao-agente-de-voz/README.md)

## Engenharia agêntica (AI SDLC)

Construir com agentes de código e ajudar clientes a transformar o próprio SDLC: revisão, verificação, harness, software factories, DevEx e medição. Quem gosta de resolver problemas tende a virar FDE interno nessa frente.

**Steps do roadmap:** [7 · Engenharia agêntica e agentes de código](../temas/07-engenharia-agentica.md), [15 · AI SDLC: construir com agentes (Build without limits)](../temas/15-ai-sdlc.md)

**Temas-chave:** [Software factories](../temas/15-ai-sdlc.md#sdlc-fabrica), [Qualidade embutida no harness](../temas/15-ai-sdlc.md#sdlc-harness-qualidade), [Medir o impacto real da IA](../temas/15-ai-sdlc.md#sdlc-medicao), [Developer experience, plataformas e portais](../temas/15-ai-sdlc.md#sdlc-devex)

**Projetos:** [Sua bancada de engenharia agêntica](../projetos/00-bancada-de-engenharia-agentica/README.md), [Produção e operação da plataforma Aurora](../projetos/05-producao-e-operacao/README.md)

## Uma sugestão para o seu perfil

Com 3 anos de analytics engineering e 5 de desenvolvimento, **Dados e retrieval** é a especialização onde você já começa na frente: clientes com data warehouse querem agentes que respondam com números certos e auditáveis, e pouca gente sabe modelar a camada semântica que torna isso confiável. **Avaliação e qualidade** combina bem com ela, porque medir é o seu dia a dia. É uma sugestão; a escolha é sua.
