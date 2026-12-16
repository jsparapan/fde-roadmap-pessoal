# M7 · Segurança e confiança

**Duração:** 1 semana

[← M6](M06-rag-e-dados.md) · [Plano](README.md) · [M8 →](M08-modelos-latencia-e-custo.md)

> Saber responder ao time de segurança do cliente: o que o modelo pode dizer, o que pode fazer e como alguém tentaria quebrá-lo.

## Temas essenciais

- [ ] [Prompt injection](../temas/09-seguranca-e-confianca.md#prompt-injection): Instruções maliciosas escondidas em dados. O maior risco quando o agente lê e-mails, documentos ou páginas. · [ler](https://outcomeschool.com/blog/prompt-injection-in-llms)
- [ ] [Guardrails](../temas/09-seguranca-e-confianca.md#guardrails) `visto`: Verificações antes e depois do modelo. Uma das camadas de controle compensatório. · [ler](https://outcomeschool.com/blog/how-do-llm-guardrails-work)
- [ ] [Agent security](../temas/09-seguranca-e-confianca.md#agent-security): Sandbox, menor privilégio e ferramentas confiáveis. Corresponde ao desenho do runtime e das permissões. · [ler](https://outcomeschool.com/blog/ai-agent-security)
- [ ] [Jailbreaking](../temas/09-seguranca-e-confianca.md#jailbreaking): Tentativas do usuário de burlar regras. Entra no conjunto de testes adversariais. · [ler](https://outcomeschool.com/blog/jailbreaking-in-llms)

## Complementares (quando sobrar tempo ou o assunto pedir)

- [ ] [Data poisoning](../temas/09-seguranca-e-confianca.md#data-poisoning): Dados contaminados de propósito. Relevante ao indexar fontes externas. · [ler](https://outcomeschool.com/blog/data-poisoning)
- [ ] [Watermarking](../temas/09-seguranca-e-confianca.md#watermarking): Marcar texto gerado por IA. Leitura de contexto regulatório. · [ler](https://outcomeschool.com/blog/how-does-llm-watermarking-work)

## Exercício

Ataque o seu agente do M5 com uma instrução maliciosa escondida num "comentário de cliente". Adicione defesas (separar instruções de dados, guardrail de saída, ferramenta só de leitura) e repita o ataque. Anote o que funcionou.

## Autoavaliação: eu consigo...

- [ ] Explicar prompt injection indireta com um exemplo.
- [ ] Aplicar menor privilégio às ferramentas de um agente.
- [ ] Montar um pequeno conjunto de testes adversariais.

## Onde isso aparece no trabalho de FDE

Passos do fluxo (estudado no M10) que usam estes temas: [04 · Desenhar a plataforma do agente](../fluxo/04-plataforma.md), [09 · Montar o ambiente de produção](../fluxo/09-ambiente-de-producao.md)

## Minhas notas

_O que aprendi, dúvidas, o que quero aprofundar._
