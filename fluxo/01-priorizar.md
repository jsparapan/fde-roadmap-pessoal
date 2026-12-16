# Passo 01 · Priorizar o caso de uso

**Fase 1 · Priorizar**

[Fluxo](README.md) · [02 Descobrir o caso de uso →](02-descobrir.md)

> Sair de dezenas de ideias para poucos casos de alto valor que dá para construir agora.

## O que acontece

- Antes de tudo, a empresa define a estratégia de IA: quão longe e quão rápido quer ir, e em que ritmo (incremental, transformação em paralelo ou construção nativa em IA).
- Portão 1, tem formato de agente? Primeiro descarte o mais simples: produto pronto, modelo de ML (previsão), solver de otimização, código comum (passos determinísticos) ou uma única chamada de API (classificar ou resumir).
- Checklist técnico: vários passos orquestrados, exige julgamento, dirigível por SOP ou política, saída estruturada verificável, gatilho/entrada/"pronto" definíveis.
- Checklist comercial: valor mensurável, volume que paga o ROI, perfil de erro tolerável, controles compensatórios (maker-checker, conciliações), relevância no próximo ano.
- Portão 2, está pronto? Sistemas e ambientes, conhecimento do processo, acesso a dados de produção, pessoas (DRI, SMEs com horas, engenheiro de conectores, patrocinador) e revisão de segurança iniciada.
- Quatro saídas: construir, adiar, redirecionar ou backlog.

## Entregáveis

- [ ] Decisão documentada (construir/adiar/redirecionar/backlog)
- [ ] Lista de prontidão com cada item confirmado ou datado
- [ ] Pedidos de acesso e revisões de segurança abertos no dia 1

Template: [`templates/checklist-priorizacao.md`](../templates/checklist-priorizacao.md)

## O que você precisa saber

**Essencial** (sem isso você trava neste passo):

- [As seis palavras](../temas/00-essenciais.md#seis-palavras) `visto`: Vídeo-mapa dos seis conceitos. Serve para você conseguir explicar cada um em uma frase e dizer quando ele entra na solução.
- [LLM vs agent](../temas/06-agentes-e-ferramentas.md#llm-vs-agent) `visto`: Quando uma chamada basta e quando precisa de agente. É o Portão 1 do fluxo.
- [Agent vs chatbot](../temas/06-agentes-e-ferramentas.md#agent-vs-chatbot): Conversar vs agir. Muitos pedidos de "chatbot" são na verdade agentes, e vice-versa.
- [Prompt chaining](../temas/04-prompt-e-contexto.md#prompt-chaining): Quebrar a tarefa em chamadas encadeadas. Muitas vezes resolve sem precisar de um agente.
- [RAG vs fine-tuning](../temas/11-fine-tuning.md#rag-vs-ft) `visto`: RAG para conhecimento que muda; fine-tuning para comportamento estável. Pergunta clássica da primeira reunião.
- [SLM](../temas/03-escolha-de-modelo.md#slm): Modelos pequenos, baratos e rápidos. Bons para classificação e roteamento, e para rodar no ambiente do cliente.
- [LRM](../temas/03-escolha-de-modelo.md#lrm): Modelos que "pensam" antes de responder. Melhores em julgamento com várias etapas, mais caros e lentos.
- [Supervisionado](../temas/01-ml-essencial.md#supervisionado): Com rótulo vs sem rótulo. No mundo FDE: se o cliente tem histórico rotulado, talvez um classificador simples bata um agente.
- [Machine learning](../temas/01-ml-essencial.md#machine-learning): O que é aprender padrões a partir de dados. Base para separar problemas de previsão (ML) de problemas de julgamento com linguagem (LLM).

**Para aprofundar** (quando o caso pedir):

- [Agentic vs generative](../temas/06-agentes-e-ferramentas.md#agentic-vs-generative) `visto`
- [LLM routing](../temas/03-escolha-de-modelo.md#llm-routing) `visto`
- [Test time compute](../temas/03-escolha-de-modelo.md#test-time-compute)
- [Int customer](../temas/14-entrevistas.md#int-customer)
- [Developer experience, plataformas e portais](../temas/15-ai-sdlc.md#sdlc-devex)
- [Medir o impacto real da IA](../temas/15-ai-sdlc.md#sdlc-medicao)

## Autoavaliação: eu consigo...

- [ ] Explicar a um gestor, em 2 minutos, por que um caso é ou não é um agente.
- [ ] Apontar quais passos de um processo devem virar código determinístico.
- [ ] Listar os itens de prontidão que mais atrasam projetos e quem é dono de cada um.
- [ ] Estimar volume e custo de erro de um processo para dizer se o ROI fecha.

## Perguntas para fazer ao cliente

- Quantos casos por mês? Quanto tempo cada um leva hoje?
- O que acontece quando alguém erra hoje? Quem percebe?
- Existe SOP escrito? Está atualizado?
- Quem decide quando há divergência?
- Quais sistemas são tocados e já temos acesso a eles?

## Decisões que aparecem aqui

- [Isso precisa mesmo de um agente?](../caminhos/decisoes.md#d-agente)

## Onde praticar

- [Triagem de mensagens de clientes](../projetos/01-triagem-de-mensagens/README.md)
- [Agente de análise de reembolso (fluxo completo)](../projetos/04-agente-de-reembolso/README.md)

## Minhas notas

_Escreva aqui o que aprendeu ao aplicar este passo num projeto._
