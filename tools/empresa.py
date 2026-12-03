
import json

from database.consultas import buscar_info_empresa


def consultar_info_empresa() -> str:
    """Retorna informações gerais da pizzaria."""

    informacoes = buscar_info_empresa()

    return json.dumps(
        informacoes,
        ensure_ascii=False
    )
