"""Números de pedido no formato da Olist: 32 caracteres hexadecimais (ex.: e481f51cbdc54678b7cc49136f2d6af7).

Clientes escrevem o número de jeitos variados ("#E481F51C-BDC5...", com espaços, maiúsculas).
Estas funções são determinísticas: o agente não precisa (nem deve) fazer isso no prompt.
"""

import re

_HEX32 = re.compile(r"(?<![0-9a-f])[0-9a-f]{32}(?![0-9a-f])")
_SEPARADORES = re.compile(r"[\s#\-_.]")


def normalizar_pedido(texto: str) -> str:
    """Remove separadores comuns (espaço, #, -, _, .) e põe em minúsculas."""
    return _SEPARADORES.sub("", texto).lower()


def pedido_valido(texto: str) -> bool:
    """True se, depois de normalizado, o texto é exatamente um número de pedido."""
    return bool(re.fullmatch(r"[0-9a-f]{32}", normalizar_pedido(texto)))


def extrair_pedido(mensagem: str) -> str | None:
    """Acha o primeiro número de pedido escrito por inteiro numa mensagem livre."""
    achado = _HEX32.search(mensagem.lower())
    return achado.group(0) if achado else None
