from hypothesis import given
from hypothesis import strategies as st

from aurora_kit import extrair_pedido, normalizar_pedido, pedido_valido

EXEMPLO = "e481f51cbdc54678b7cc49136f2d6af7"
hex32 = st.text(alphabet="0123456789abcdef", min_size=32, max_size=32)
# texto sem nenhum caractere hexadecimal, para não "colar" no número
texto_livre = st.text(alphabet=" .,!?:;ghijklmnopqrstuvwxyzGHIJKLMNOPQRSTUVWXYZçãéô\n")


# ---- testes comuns: casos que eu conheço ----

def test_normaliza_formatos_comuns():
    assert normalizar_pedido("#E481F51C-BDC5-4678-B7CC-49136F2D6AF7") == EXEMPLO
    assert normalizar_pedido("  e481 f51c bdc5 4678 b7cc 4913 6f2d 6af7 ") == EXEMPLO


def test_valida_e_rejeita():
    assert pedido_valido(EXEMPLO)
    assert not pedido_valido(EXEMPLO[:-1])
    assert not pedido_valido("pedido 123")


def test_extrai_de_mensagem_real():
    msg = f"Oi, meu pedido {EXEMPLO.upper()} não chegou até hoje!"
    assert extrair_pedido(msg) == EXEMPLO
    assert extrair_pedido("não lembro o número do pedido") is None


# ---- testes baseados em propriedades: casos que eu não pensei ----

@given(st.text())
def test_normalizar_e_idempotente(s):
    assert normalizar_pedido(normalizar_pedido(s)) == normalizar_pedido(s)


@given(hex32, texto_livre, texto_livre)
def test_sempre_acha_pedido_no_meio_do_texto(pedido, antes, depois):
    assert extrair_pedido(antes + pedido.upper() + depois) == pedido


@given(texto_livre)
def test_nunca_inventa_pedido(s):
    assert extrair_pedido(s) is None
