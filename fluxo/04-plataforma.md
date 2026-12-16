# Passo 04 · Desenhar a plataforma do agente

**Fase 2 · Descobrir e desenhar**

[← 03 Desenhar a arquitetura do agente](03-arquitetura-do-agente.md) · [Fluxo](README.md) · [05 Desenhar os critérios de aceite →](05-criterios-de-aceite.md)

> Definir como o agente se conecta aos sistemas e onde roda com segurança.

## O que acontece

- Servidores MCP: em geral um por sistema de origem, com ferramentas desenhadas por tarefa, não espelhando cada endpoint.
- Runtime em sandbox: isolamento, gestão de credenciais e acesso de rede.
- Infra de suporte: ciclo de vida de containers, estado das sessões e observabilidade.
- Hospedagem: na Anthropic (Claude Managed Agents), em terceiro ou self-hosted, decidida pelas restrições de dados, de operação e de quem mantém depois.
- Uma plataforma compartilhada por empresa ou unidade de negócio, não uma por caso de uso.

## Entregáveis

- [ ] Lista de servidores MCP e ferramentas por tarefa
- [ ] Decisão de hospedagem com justificativa
- [ ] Desenho de credenciais, rede e observabilidade

## O que você precisa saber

**Essencial** (sem isso você trava neste passo):

- [Function calling](../temas/06-agentes-e-ferramentas.md#function-calling) `visto`: O modelo pede para chamar uma função com argumentos estruturados. É a base de toda ferramenta.
- [MCP](../temas/06-agentes-e-ferramentas.md#mcp) `visto`: Protocolo padrão para ligar agentes a sistemas. No fluxo da Anthropic, um servidor MCP por sistema do cliente.
- [MCP vs API](../temas/06-agentes-e-ferramentas.md#mcp-vs-api): Por que não expor a API crua: ferramentas devem ser desenhadas por tarefa, não por endpoint.
- [Agent skills](../temas/06-agentes-e-ferramentas.md#agent-skills) `visto`: Pacotes de instruções e scripts que o agente carrega quando precisa. Uma das peças que você ajusta no hillclimbing.
- [Constrained decoding](../temas/06-agentes-e-ferramentas.md#constrained-decoding): Forçar a saída a seguir um schema. Garante saída estruturada e verificável.
- [Agent security](../temas/09-seguranca-e-confianca.md#agent-security): Sandbox, menor privilégio e ferramentas confiáveis. Corresponde ao desenho do runtime e das permissões.
- [Observability](../temas/08-avaliacao-e-observabilidade.md#observability) `visto`: Traces, spans e métricas. Sem isso não dá para ler o que o agente fez nem fazer hillclimbing.
- [Cloud vs device](../temas/12-system-design-e-infra.md#cloud-vs-device): Onde o modelo roda e por quê. Entra na decisão de hospedagem do Passo 04.
- [Segurança de agentes de código](../temas/15-ai-sdlc.md#sdlc-seguranca): Sandboxes, políticas, credenciais de curta duração, guias de segurança para agentes de código e planejamento pós-quântico. Para o FDE: Times de segurança do cliente vão perguntar como você roda agentes no ambiente deles.

**Para aprofundar** (quando o caso pedir):

- [LLM gateway](../temas/12-system-design-e-infra.md#llm-gateway)
- [Model serving](../temas/12-system-design-e-infra.md#model-serving) `visto`
- [LLMOps](../temas/12-system-design-e-infra.md#llmops)
- [vLLM](../temas/10-latencia-e-custo.md#vllm) `visto`
- [GPU memory](../temas/10-latencia-e-custo.md#gpu-memory) `visto`
- [Developer experience, plataformas e portais](../temas/15-ai-sdlc.md#sdlc-devex)
- [Software factories](../temas/15-ai-sdlc.md#sdlc-fabrica)

## Autoavaliação: eu consigo...

- [ ] Desenhar as ferramentas de um servidor MCP pensando na tarefa do agente, não na API.
- [ ] Explicar sandbox, menor privilégio e gestão de credenciais para o time de segurança do cliente.
- [ ] Comparar as três opções de hospedagem para um cliente com dados restritos.

## Perguntas para fazer ao cliente

- Para onde os dados podem ir?
- Quem opera a plataforma depois que eu sair?
- Já existe gateway de LLM ou padrão de observabilidade na empresa?

## Decisões que aparecem aqui

- [Onde o agente roda?](../caminhos/decisoes.md#d-hospedagem)
- [O sistema do cliente não tem API boa. E agora?](../caminhos/decisoes.md#d-legado)

## Onde praticar

- [Analista de dados conversacional (text-to-SQL + MCP)](../projetos/02-analista-de-dados-conversacional/README.md)
- [Agente de análise de reembolso (fluxo completo)](../projetos/04-agente-de-reembolso/README.md)
- [Produção e operação da plataforma Aurora](../projetos/05-producao-e-operacao/README.md)

## Minhas notas

_Escreva aqui o que aprendeu ao aplicar este passo num projeto._
