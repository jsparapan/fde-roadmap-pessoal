# aurora_kit

Pacote com utilitários reaproveitados pelos projetos da Varejo Aurora (P1 em diante).

```bash
cd aurora_kit
uv run pytest
```

## O que tem
- `aurora_kit.pedidos`: normalizar e extrair números de pedido (formato da Olist: 32 caracteres hexadecimais).

## Por que existe
É a peça de "código determinístico" da bancada (P0): o que dá para resolver com código fica aqui, testado, em vez de ficar no prompt do agente.
