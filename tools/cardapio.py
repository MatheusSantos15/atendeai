
import json

from database.consultas import buscar_produtos


def consultar_cardapio(produto: str = "") -> str:
    """Consulta produtos cadastrados no cardápio."""

    resultados = buscar_produtos(produto)

    if not resultados:
        return json.dumps(
            {
                "encontrado": False,
                "mensagem": "Nenhum produto encontrado."
            },
            ensure_ascii=False
        )

    return json.dumps(
        {
            "encontrado": True,
            "quantidade": len(resultados),
            "produtos": resultados
        },
        ensure_ascii=False
    )
