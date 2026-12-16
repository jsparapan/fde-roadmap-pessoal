# Plano de estudo

Onze módulos em sequência, do básico ao fechamento. Cada módulo tem temas (essenciais primeiro), um exercício curto, uma autoavaliação e os projetos que ele libera. Depois dos módulos vêm as especializações. O fluxo de trabalho do FDE (13 passos) é o último módulo, quando tudo se junta.

## Como estudar cada módulo

1. **Leia os temas essenciais que não estão marcados `visto`.** Os `visto` você já estudou na trilha anterior: revise só se travar.
2. **Explique cada tema em `notas/`** com as suas palavras, sem olhar a fonte. Se não conseguir, volte ao texto.
3. **Faça o exercício** (1 a 2 horas). É ele que transforma leitura em habilidade.
4. **Autoavalie-se.** Marque um tema como dominado só quando conseguir explicar e decidir sobre ele sem ajuda.
5. **Quando um projeto for liberado,** decida se faz agora ou depois. Projetos são opcionais, mas são onde você mais aprende.

Ritmo realista em paralelo ao trabalho: 4 a 6 horas por semana, dois terços lendo e explicando e um terço no exercício.

## A sequência

```mermaid
flowchart TD
  M0["M0 · Ponto de partida"]
  M1["M1 · Como LLMs funcionam"]
  M0 --> M1
  M2["M2 · Prompt e contexto"]
  M1 --> M2
  M3["M3 · Avaliação (evals)"]
  M2 --> M3
  M4["M4 · Construir com agentes de código (AI SDLC)"]
  M3 --> M4
  M5["M5 · Agentes, ferramentas e MCP"]
  M4 --> M5
  M6["M6 · RAG e dados estruturados"]
  M5 --> M6
  M7["M7 · Segurança e confiança"]
  M6 --> M7
  M8["M8 · Modelos, latência e custo"]
  M7 --> M8
  M9["M9 · Produção e system design"]
  M8 --> M9
  M10["M10 · Fechamento: o fluxo do FDE"]
  M9 --> M10
  M4 -.-> P0(["P0 · projeto"])
  M4 -.-> P1(["P1 · projeto"])
  M6 -.-> P2(["P2 · projeto"])
  M6 -.-> P3(["P3 · projeto"])
  M9 -.-> P4(["P4 · projeto"])
  M9 -.-> P5(["P5 · projeto"])
  M10 --> ESP["Especializações"]
  classDef p fill:#fff1e6,stroke:#ff7a1a,color:#10223a
  class P0,P1,P2,P3,P4,P5 p
```

| Módulo | Duração | Temas essenciais | Já vistos | Libera |
|---|---|---|---|---|
| [M0 · Ponto de partida](M00-ponto-de-partida.md) | 2–3 dias | 1 | 1 | — |
| [M1 · Como LLMs funcionam](M01-como-llms-funcionam.md) | 1–2 semanas | 11 | 6 | — |
| [M2 · Prompt e contexto](M02-prompt-e-contexto.md) | 1 semana | 7 | 3 | — |
| [M3 · Avaliação (evals)](M03-avaliacao.md) | 2 semanas | 5 | 2 | — |
| [M4 · Construir com agentes de código (AI SDLC)](M04-construir-com-agentes-de-codigo.md) | 1 semana | 7 | 0 | [Sua bancada de engenharia agêntica](../projetos/00-bancada-de-engenharia-agentica/README.md), [Triagem de mensagens de clientes](../projetos/01-triagem-de-mensagens/README.md) |
| [M5 · Agentes, ferramentas e MCP](M05-agentes-e-ferramentas.md) | 2 semanas | 12 | 9 | — |
| [M6 · RAG e dados estruturados](M06-rag-e-dados.md) | 2 semanas | 12 | 10 | [Analista de dados conversacional (text-to-SQL + MCP)](../projetos/02-analista-de-dados-conversacional/README.md), [Assistente de políticas com RAG](../projetos/03-assistente-de-politicas-rag/README.md) |
| [M7 · Segurança e confiança](M07-seguranca-e-confianca.md) | 1 semana | 4 | 1 | — |
| [M8 · Modelos, latência e custo](M08-modelos-latencia-e-custo.md) | 1 semana | 7 | 2 | — |
| [M9 · Produção e system design](M09-producao-e-system-design.md) | 2 semanas | 7 | 1 | [Agente de análise de reembolso (fluxo completo)](../projetos/04-agente-de-reembolso/README.md), [Produção e operação da plataforma Aurora](../projetos/05-producao-e-operacao/README.md) |
| [M10 · Fechamento: o fluxo do FDE](M10-o-fluxo-do-fde.md) | 2 semanas | 3 | 0 | — |

## Depois dos módulos

- **Especializações:** [`caminhos/especializacoes.md`](../caminhos/especializacoes.md). Algumas podem começar antes do fim (cada uma diz a partir de qual módulo).
- **Projetos:** [`projetos/`](../projetos/README.md), cada um com os módulos que precisa.
- **Referência:** [`temas/`](../temas/README.md) (todos os temas por step do roadmap), [`caminhos/pre-requisitos.md`](../caminhos/pre-requisitos.md) e [`caminhos/decisoes.md`](../caminhos/decisoes.md).
