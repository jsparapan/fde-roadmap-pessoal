# P7 · Especialização: destilar a triagem num modelo pequeno

**Nível:** Especialização · **Duração estimada:** 2–3 semanas

[← Projetos](../README.md)

**Antes de começar, termine:** [M8 · Modelos, latência e custo](../../estudo/M08-modelos-latencia-e-custo.md), [Especialização: Customização de modelos](../../caminhos/especializacoes.md#customizacao)

## O problema do cliente

A triagem do P1 roda em alto volume. A Aurora pergunta se dá para cortar custo com um modelo pequeno, talvez rodando na própria infra.

## A lição de FDE

Decidir com dados quando fine-tuning compensa: gerar rótulos com o modelo grande, revisar, treinar um modelo pequeno com LoRA, servir localmente e comparar custo e qualidade no mesmo harness do P1.

## Passos do fluxo exercitados

- [08 · Hillclimbing nos evals](../../fluxo/08-hillclimbing.md)
- [13 · Manter o agente](../../fluxo/13-manter.md)

## Temas que você vai aplicar

[Distillation](../../temas/11-fine-tuning.md#distillation), [SLM](../../temas/03-escolha-de-modelo.md#slm), [Fine tuning](../../temas/11-fine-tuning.md#fine-tuning) `visto`, [LoRA](../../temas/11-fine-tuning.md#lora) `visto`, [QLoRA](../../temas/11-fine-tuning.md#qlora) `visto`, [Synthetic data](../../temas/11-fine-tuning.md#synthetic-data) `visto`, [Quantization](../../temas/10-latencia-e-custo.md#quantization) `visto`, [GGUF](../../temas/10-latencia-e-custo.md#gguf) `visto`, [Ollama](../../temas/10-latencia-e-custo.md#ollama) `visto`, [vLLM](../../temas/10-latencia-e-custo.md#vllm) `visto`, [RAG vs fine-tuning](../../temas/11-fine-tuning.md#rag-vs-ft) `visto`

## Dados

Mensagens da Olist rotuladas pelo classificador do P1 (revisadas por você).

## Entregáveis

- [ ] Dataset de treino com rótulos revisados
- [ ] Modelo pequeno ajustado com LoRA
- [ ] Serving local (Ollama ou vLLM)
- [ ] Relatório: qualidade e custo por mil mensagens, grande vs pequeno

## Roteiro de implementação

1. [ ] Gerar rótulos com o modelo grande e revisar uma amostra.
2. [ ] Separar treino/validação; nunca misturar com o conjunto guardado do P1.
3. [ ] Treinar com LoRA/QLoRA.
4. [ ] Quantizar e servir localmente.
5. [ ] Rodar o harness do P1 e comparar.
6. [ ] Escrever a recomendação como se fosse para o cliente.

## Pronto quando

- [ ] Recomendação sustentada por números do harness

## Stack sugerida

Python, biblioteca de fine-tuning com PEFT/LoRA, GPU em nuvem por hora ou Colab, Ollama/vLLM. (Sugestão; troque pelo que fizer sentido.)

## Extensões

- Roteamento: pequeno para casos fáceis, grande para os de baixa confiança.

## Diário do projeto

| Data | Versão | Nota no eval | O que mudei | Próximo passo |
|---|---|---|---|---|
| | v1 | | | |
