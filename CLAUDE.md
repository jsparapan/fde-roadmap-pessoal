# Regras deste repositório

Este é o meu repositório pessoal de estudo e prática para Forward Deployed Engineer.
O mapa está no `README.md`; o fluxo de trabalho em `fluxo/`; os projetos em `projetos/`.

## Como trabalhar aqui
- Cada projeto fica em `projetos/<nn-nome>/`. Antes de escrever código, preencha o template do passo do fluxo (em `templates/`) dentro da pasta do projeto.
- Para criar a estrutura de um projeto, use a skill `novo-projeto`.
- Código compartilhado entre projetos vai no pacote `aurora_kit/`.
- Python: sempre via `uv` (o repositório fixa o 3.12 em `.python-version`). Nunca use `pip install` direto.
- Rodar os testes do pacote: `cd aurora_kit && uv run pytest`.

## Regras que não mudam
- Nunca edite arquivos dentro de pastas `tests/` sem que eu peça explicitamente. Se um teste falhar, corrija o código, não o teste.
- Nunca enfraqueça um teste (apagar asserts, aumentar tolerância, pular casos) para fazê-lo passar.
- Nunca coloque chaves de API, senhas ou tokens em arquivos. Use variáveis de ambiente.
- Não suba dados brutos (CSVs da Olist) para o Git; eles ficam em `data/raw/`, que está no `.gitignore`.
- Antes de dizer que terminou, rode os testes e mostre a saída.

## Estilo
- Textos e documentação em português; nomes técnicos em inglês quando forem termos da área.
- Commits pequenos, com mensagem dizendo o porquê.
