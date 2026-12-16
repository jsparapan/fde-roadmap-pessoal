# Projetos: roteiro de implementação

Projetos práticos para fechar a lacuna entre estudar e implementar. Todos são para o mesmo cliente fictício. Cada projeto fica liberado quando você termina os módulos indicados; não precisa fazê-los todos, mas o P0, o P1 e o P4 dão a maior parte do aprendizado prático.

[← Plano de estudo](../estudo/README.md)

## O cliente

**Varejo Aurora** é um e-commerce brasileiro fictício. Para ter dados reais, use o
[dataset público de e-commerce da Olist no Kaggle](https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce)
(pedidos, pagamentos, entregas, produtos, vendedores e avaliações com comentários em português).
A licença informada é CC BY-NC-SA 4.0 (uso não comercial, compartilhar igual): confira na página do dataset antes de publicar dados derivados, e não suba os CSVs para o repositório. Cada projeto é um "engajamento" seu como FDE
dentro da Aurora, e eles se encadeiam: o que você constrói num projeto é reaproveitado no seguinte, igual à
plataforma compartilhada do fluxo da Anthropic.

## Ordem e cobertura do fluxo

| Projeto | Liberado depois de | Nível | Semanas | 01 | 02 | 03 | 04 | 05 | 06 | 07 | 08 | 09 | 10 | 11 | 12 | 13 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| [P0 · Sua bancada de engenharia agêntica](00-bancada-de-engenharia-agentica/README.md) | M4 | Começo | 1 |  |  |  |  |  | ● | ● | ● |  |  |  |  |  |
| [P1 · Triagem de mensagens de clientes](01-triagem-de-mensagens/README.md) | M3, M4 | Começo | 1–2 | ● | ● |  |  | ● | ● | ● | ● |  |  |  |  |  |
| [P2 · Analista de dados conversacional (text-to-SQL + MCP)](02-analista-de-dados-conversacional/README.md) | M5, M6 | Intermediário | 2–3 |  | ● | ● | ● |  | ● | ● | ● | ● |  |  |  |  |
| [P3 · Assistente de políticas com RAG](03-assistente-de-politicas-rag/README.md) | M6 | Intermediário | 2–3 |  | ● |  |  |  | ● | ● | ● |  |  |  |  |  |
| [P4 · Agente de análise de reembolso (fluxo completo)](04-agente-de-reembolso/README.md) | M7, M9 | Avançado | 4–6 | ● | ● | ● | ● | ● | ● | ● | ● | ● | ● | ● | ● |  |
| [P5 · Produção e operação da plataforma Aurora](05-producao-e-operacao/README.md) | M9 | Avançado | 2–3 |  |  |  | ● |  |  |  |  | ● | ● |  | ● | ● |
| [P6 · Especialização: agente de voz "Onde está meu pedido?"](06-especializacao-agente-de-voz/README.md) | M5, voz | Especialização | 2–4 |  |  | ● |  | ● | ● | ● |  |  | ● |  |  |  |
| [P7 · Especialização: destilar a triagem num modelo pequeno](07-especializacao-destilacao/README.md) | M8, customizacao | Especialização | 2–3 |  |  |  |  |  |  |  | ● |  |  |  |  | ● |

As colunas 01 a 13 mostram quais passos do fluxo do FDE (o fechamento do plano, M10) cada projeto exercita. As semanas são uma estimativa grosseira para quem estuda em paralelo ao trabalho.

```mermaid
flowchart LR
  P0[P0 Bancada agêntica] --> P1[P1 Triagem]
  P1 --> P2[P2 Analista de dados]
  P1 --> P7[P7 Destilação]
  P2 --> P4[P4 Agente de reembolso]
  P3[P3 Políticas RAG] --> P4
  P4 --> P5[P5 Produção]
  P4 --> P6[P6 Voz]
  P1 --> P5
  P2 --> P5
```

## Regras para todos os projetos

- Comece pelo template do passo, não pelo código.
- Escreva o harness de avaliação antes da primeira versão do agente.
- Versione prompts e registre a nota de cada versão.
- Cada projeto tem seu `README.md` com: decisão, resultado, o que aprendeu. Isso vira portfólio e roteiro de entrevista.
- Nunca coloque chaves de API no repositório: use variáveis de ambiente e um `.env` fora do Git.
