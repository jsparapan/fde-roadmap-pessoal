# M2 · Prompt e contexto

**Duração:** 1 semana

[← M1](M01-como-llms-funcionam.md) · [Plano](README.md) · [M3 →](M03-avaliacao.md)

> Dominar a alavanca mais barata de qualidade: instruções e contexto bem montados.

## Temas essenciais

- [ ] [Prompt engineering](../temas/04-prompt-e-contexto.md#prompt-engineering) `visto`: Escrever instruções que o modelo segue bem. Num agente, o SOP do cliente vira o núcleo do prompt. · [ler](https://outcomeschool.com/blog/prompt-engineering)
- [ ] [System prompt](../temas/04-prompt-e-contexto.md#system-prompt) `visto`: A instrução fixa que define papel, regras e formato. É a primeira peça que você ajusta no hillclimbing. · [ler](https://outcomeschool.com/blog/system-prompt)
- [ ] [In context learning](../temas/04-prompt-e-contexto.md#in-context-learning): Ensinar com exemplos dentro do prompt. Casos difíceis do golden dataset viram exemplos. · [ler](https://outcomeschool.com/blog/in-context-learning)
- [ ] [Chain-of-thought](../temas/04-prompt-e-contexto.md#cot): Pedir o raciocínio passo a passo. Melhora julgamento e deixa o trace auditável. · [ler](https://outcomeschool.com/blog/how-does-chain-of-thought-prompting-work)
- [ ] [Prompt chaining](../temas/04-prompt-e-contexto.md#prompt-chaining): Quebrar a tarefa em chamadas encadeadas. Muitas vezes resolve sem precisar de um agente. · [ler](https://outcomeschool.com/blog/how-does-prompt-chaining-work)
- [ ] [Context engineering](../temas/04-prompt-e-contexto.md#context-engineering) `visto`: Decidir o que entra no contexto, quando e em que ordem. É o trabalho central de quem constrói agentes. · [ler](https://outcomeschool.com/blog/context-engineering)
- [ ] [Prompt caching](../temas/04-prompt-e-contexto.md#prompt-caching): Reaproveitar a parte fixa do prompt entre chamadas. Corta custo e latência com quase nenhum esforço. · [ler](https://outcomeschool.com/blog/how-does-prompt-caching-work)

## Complementares (quando sobrar tempo ou o assunto pedir)

- [ ] [Self consistency](../temas/04-prompt-e-contexto.md#self-consistency): Gerar várias respostas e ficar com a mais frequente. Troca custo por confiabilidade. · [ler](https://outcomeschool.com/blog/self-consistency-prompting)
- [ ] [Tree of thoughts](../temas/04-prompt-e-contexto.md#tree-of-thoughts): Explorar vários caminhos de raciocínio. Técnica de nicho; saiba que existe. · [ler](https://outcomeschool.com/blog/how-does-tree-of-thoughts-work)
- [ ] [Context compaction](../temas/04-prompt-e-contexto.md#context-compaction): Resumir o histórico para caber no contexto. Necessário em agentes de tarefas longas. · [ler](https://outcomeschool.com/blog/how-does-context-compaction-work)

## Exercício

Escreva 10 regras de uma política de troca fictícia e transforme-as num system prompt. Teste com 10 perguntas; depois acrescente 3 exemplos difíceis (few-shot) e compare as respostas. Por fim, quebre uma tarefa em duas chamadas encadeadas e compare com a versão de uma chamada só.

## Autoavaliação: eu consigo...

- [ ] Transformar um procedimento escrito (SOP) num system prompt.
- [ ] Escolher entre exemplos, cadeia de raciocínio e encadeamento de chamadas.
- [ ] Explicar o que é context engineering e por que vai além do prompt.

## Onde isso aparece no trabalho de FDE

Passos do fluxo (estudado no M10) que usam estes temas: [06 · Construir o protótipo](../fluxo/06-prototipo.md)

## Minhas notas

_O que aprendi, dúvidas, o que quero aprofundar._
