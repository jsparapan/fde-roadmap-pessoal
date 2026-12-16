# Passo 06 · Construir o protótipo

**Fase 3 · Construir, avaliar e provar em produção**

[← 05 Desenhar os critérios de aceite](05-criterios-de-aceite.md) · [Fluxo](README.md) · [07 Criar os evals →](07-evals.md)

> Ter uma demo funcionando em dias, a partir do SOP e do ARD.

## O que acontece

- Protótipo do dia zero com quatro peças: system prompt, skills, ferramentas e conhecimento.
- Mostrar cedo: SMEs reagem a uma demo muito mais rápido que a uma especificação, e o patrocinador vê progresso.

## Entregáveis

- [ ] Demo funcionando sobre dados reais ou snapshots

## O que você precisa saber

**Essencial** (sem isso você trava neste passo):

- [System prompt](../temas/04-prompt-e-contexto.md#system-prompt) `visto`: A instrução fixa que define papel, regras e formato. É a primeira peça que você ajusta no hillclimbing.
- [Prompt engineering](../temas/04-prompt-e-contexto.md#prompt-engineering) `visto`: Escrever instruções que o modelo segue bem. Num agente, o SOP do cliente vira o núcleo do prompt.
- [Context engineering](../temas/04-prompt-e-contexto.md#context-engineering) `visto`: Decidir o que entra no contexto, quando e em que ordem. É o trabalho central de quem constrói agentes.
- [In context learning](../temas/04-prompt-e-contexto.md#in-context-learning): Ensinar com exemplos dentro do prompt. Casos difíceis do golden dataset viram exemplos.
- [Function calling](../temas/06-agentes-e-ferramentas.md#function-calling) `visto`: O modelo pede para chamar uma função com argumentos estruturados. É a base de toda ferramenta.
- [RAG](../temas/05-rag.md#rag) `visto`: Buscar trechos relevantes e entregá-los ao modelo antes da resposta. Resolve "o modelo não conhece nossos dados".
- [Hybrid search](../temas/05-rag.md#hybrid-search) `visto`: Combinar palavra-chave e semântica. Costuma ser o melhor padrão inicial em dados corporativos.
- [Chunking](../temas/05-rag.md#chunking) `visto`: Como cortar documentos em pedaços. Chunking ruim é a causa mais comum de RAG ruim.
- [Claude code](../temas/07-engenharia-agentica.md#claude-code): Agente de código. No fluxo da Anthropic, ajuda a revisar rodadas de eval e propor correções.
- [Harness](../temas/07-engenharia-agentica.md#harness): Construir o "arnês" em volta do modelo: ferramentas, contexto, verificações. É onde mora a confiabilidade.
- [Qualidade embutida no harness](../temas/15-ai-sdlc.md#sdlc-harness-qualidade): Colocar testes, verificações e travas no ambiente do agente de código (e impedir que ele afrouxe testes), em vez de depender só da revisão. Para o FDE: Seu harness de desenvolvimento define a velocidade e a confiabilidade com que você entrega no cliente.
- [Skills, mods e plugins](../temas/15-ai-sdlc.md#sdlc-skills-mods): Empacotar workflows reutilizáveis para agentes de código: skills, mods e plugins, e o ecossistema de registros e coleções. Para o FDE: Skills também são peças do agente que você entrega (Passo 06); saber construí-las serve aos dois lados.

**Para aprofundar** (quando o caso pedir):

- [Chain-of-thought](../temas/04-prompt-e-contexto.md#cot)
- [LangGraph](../temas/07-engenharia-agentica.md#langgraph) `visto`
- [LangChain](../temas/07-engenharia-agentica.md#langchain) `visto`
- [Cursor](../temas/07-engenharia-agentica.md#cursor)
- [Temperature](../temas/02-como-llms-funcionam.md#temperature) `visto`
- [Streaming](../temas/02-como-llms-funcionam.md#streaming)
- [Embeddings](../temas/02-como-llms-funcionam.md#embeddings) `visto`
- [Sessões paralelas e controle de versão](../temas/15-ai-sdlc.md#sdlc-paralelismo)
- [Contexto para agentes de código](../temas/15-ai-sdlc.md#sdlc-contexto)

## Autoavaliação: eu consigo...

- [ ] Transformar um SOP num system prompt com regras, formato e casos de borda.
- [ ] Ligar duas ou três ferramentas e ver o agente completar um caso.
- [ ] Usar um agente de código para acelerar a construção sem perder o controle.

## Perguntas para fazer ao cliente

- Esse é o comportamento que você esperava? O que está faltando?

## Decisões que aparecem aqui

- [Como o modelo vai saber o que o cliente sabe?](../caminhos/decisoes.md#d-conhecimento)
- [Qual estratégia de busca usar no RAG?](../caminhos/decisoes.md#d-retrieval)
- [Qual modelo usar?](../caminhos/decisoes.md#d-modelo)

## Onde praticar

- [Triagem de mensagens de clientes](../projetos/01-triagem-de-mensagens/README.md)
- [Analista de dados conversacional (text-to-SQL + MCP)](../projetos/02-analista-de-dados-conversacional/README.md)
- [Assistente de políticas com RAG](../projetos/03-assistente-de-politicas-rag/README.md)
- [Agente de análise de reembolso (fluxo completo)](../projetos/04-agente-de-reembolso/README.md)

## Minhas notas

_Escreva aqui o que aprendeu ao aplicar este passo num projeto._
