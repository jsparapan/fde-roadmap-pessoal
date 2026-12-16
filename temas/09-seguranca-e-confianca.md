# Step 9 · Segurança e confiança

**Por que importa para o FDE:** Cliente corporativo quer saber o que o modelo pode dizer, o que pode fazer e como alguém tentaria quebrá-lo.

[← Todos os temas](README.md) · [Fluxo de trabalho](../fluxo/README.md)

<a id="guardrails"></a>
### How do LLM Guardrails work? `visto`

[Ler](https://outcomeschool.com/blog/how-do-llm-guardrails-work)

Verificações antes e depois do modelo. Uma das camadas de controle compensatório.

- **Onde estudar:** [M7 · Segurança e confiança](../estudo/M07-seguranca-e-confianca.md) (essencial)
- **Pré-requisitos:** [LLM](02-como-llms-funcionam.md#llm)
- **Usado no fluxo:** [05 · Desenhar os critérios de aceite](../fluxo/05-criterios-de-aceite.md) (essencial), [09 · Montar o ambiente de produção](../fluxo/09-ambiente-de-producao.md) (essencial), [11 · Fechar a aprovação de go-live](../fluxo/11-go-live.md) (essencial), [12 · Planejar o rollout](../fluxo/12-rollout.md) (essencial)
- **Pratique em:** [Analista de dados conversacional (text-to-SQL + MCP)](../projetos/02-analista-de-dados-conversacional/README.md), [Agente de análise de reembolso (fluxo completo)](../projetos/04-agente-de-reembolso/README.md)

<a id="prompt-injection"></a>
### What is Prompt Injection in LLMs and How Do We Defend Against It?

[Ler](https://outcomeschool.com/blog/prompt-injection-in-llms)

Instruções maliciosas escondidas em dados. O maior risco quando o agente lê e-mails, documentos ou páginas.

- **Onde estudar:** [M7 · Segurança e confiança](../estudo/M07-seguranca-e-confianca.md) (essencial)
- **Pré-requisitos:** [Function calling](06-agentes-e-ferramentas.md#function-calling)
- **Desbloqueia:** [Agent security](09-seguranca-e-confianca.md#agent-security)
- **Usado no fluxo:** [09 · Montar o ambiente de produção](../fluxo/09-ambiente-de-producao.md) (essencial)
- **Pratique em:** [Analista de dados conversacional (text-to-SQL + MCP)](../projetos/02-analista-de-dados-conversacional/README.md)

<a id="jailbreaking"></a>
### What is jailbreaking in LLMs?

[Ler](https://outcomeschool.com/blog/jailbreaking-in-llms)

Tentativas do usuário de burlar regras. Entra no conjunto de testes adversariais.

- **Onde estudar:** [M7 · Segurança e confiança](../estudo/M07-seguranca-e-confianca.md) (essencial)
- **Usado no fluxo:** [09 · Montar o ambiente de produção](../fluxo/09-ambiente-de-producao.md) (aprofundar)

<a id="agent-security"></a>
### How do we secure AI Agents? Tool Poisoning, Sandboxing, and Least Privilege Explained

[Ler](https://outcomeschool.com/blog/ai-agent-security)

Sandbox, menor privilégio e ferramentas confiáveis. Corresponde ao desenho do runtime e das permissões.

- **Onde estudar:** [M7 · Segurança e confiança](../estudo/M07-seguranca-e-confianca.md) (essencial)
- **Pré-requisitos:** [Prompt injection](09-seguranca-e-confianca.md#prompt-injection), [MCP](06-agentes-e-ferramentas.md#mcp)
- **Desbloqueia:** [Segurança de agentes de código](15-ai-sdlc.md#sdlc-seguranca)
- **Usado no fluxo:** [04 · Desenhar a plataforma do agente](../fluxo/04-plataforma.md) (essencial), [09 · Montar o ambiente de produção](../fluxo/09-ambiente-de-producao.md) (essencial)
- **Pratique em:** [Analista de dados conversacional (text-to-SQL + MCP)](../projetos/02-analista-de-dados-conversacional/README.md), [Agente de análise de reembolso (fluxo completo)](../projetos/04-agente-de-reembolso/README.md)

<a id="data-poisoning"></a>
### What is data poisoning in AI?

[Ler](https://outcomeschool.com/blog/data-poisoning)

Dados contaminados de propósito. Relevante ao indexar fontes externas.

- **Onde estudar:** [M7 · Segurança e confiança](../estudo/M07-seguranca-e-confianca.md) (complementar)
- **Usado no fluxo:** [09 · Montar o ambiente de produção](../fluxo/09-ambiente-de-producao.md) (aprofundar)

<a id="watermarking"></a>
### How does LLM Watermarking work?

[Ler](https://outcomeschool.com/blog/how-does-llm-watermarking-work)

Marcar texto gerado por IA. Leitura de contexto regulatório.

- **Onde estudar:** [M7 · Segurança e confiança](../estudo/M07-seguranca-e-confianca.md) (complementar)
- **Usado no fluxo:** [11 · Fechar a aprovação de go-live](../fluxo/11-go-live.md) (aprofundar)
