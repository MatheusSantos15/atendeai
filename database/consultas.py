import json

from contextlib import closing

from database.sqlite_db import conectar

from difflib import get_close_matches

def buscar_pedido(pedido_id):
    """Busca um pedido e seus itens no SQLite."""

    with closing(conectar()) as conexao:

        # Recuperar os dados principais do pedido
        pedido = conexao.execute(
            """
            SELECT pedido_id, cliente, total,
                   status, previsao_entrega
            FROM pedidos
            WHERE pedido_id = ?
            """,
            (str(pedido_id),)
        ).fetchone()

        # Pedido não encontrado
        if pedido is None:
            return None

        # Recuperar os produtos associados ao pedido
        itens = conexao.execute(
            """
            SELECT produtos.nome, itens_pedido.quantidade
            FROM itens_pedido
            JOIN produtos
                ON itens_pedido.produto_id = produtos.id
            WHERE itens_pedido.pedido_id = ?
            ORDER BY itens_pedido.id
            """,
            (str(pedido_id),)
        ).fetchall()

        # Reconstruir a lista de produtos no formato anterior
        lista_itens = []

        for item in itens:
            lista_itens.extend(
                [item["nome"]] * item["quantidade"]
            )

        return {
            "pedido_id": pedido["pedido_id"],
            "cliente": pedido["cliente"],
            "total": pedido["total"],
            "status": pedido["status"],
            "previsao_entrega": pedido["previsao_entrega"],
            "itens": lista_itens,
        }


def buscar_produtos(nome=""):
    """Consulta produtos por nome ou categoria no SQLite."""

    with closing(conectar()) as conexao:

        if nome and nome.strip():
            busca = nome.strip().lower()

            # Normaliza os termos de categorias
            categorias = {
                "bebida": "bebida",
                "bebidas": "bebida",
                "pizza": "pizza",
                "pizzas": "pizza",
            }

            termo = categorias.get(busca, busca)

            produtos = conexao.execute(
                """
                SELECT id, nome, categoria, descricao,
                       preco, disponivel
                FROM produtos
                WHERE LOWER(nome) LIKE ?
                   OR LOWER(categoria) LIKE ?
                ORDER BY nome
                """,
                (
                    f"%{busca}%",
                    f"%{termo}%"
                )
            ).fetchall()
                        # Busca aproximada quando nenhum produto foi encontrado
            if not produtos:
                todos_produtos = conexao.execute(
                    """
                    SELECT id, nome, categoria, descricao,
                           preco, disponivel
                    FROM produtos
                    """
                ).fetchall()

                # Compara a busca com palavras dos nomes dos produtos
                palavras = {}

                for item in todos_produtos:
                    for palavra in item["nome"].lower().split():
                        if len(palavra) >= 5:
                            palavras.setdefault(palavra, []).append(item)

                correspondencias = get_close_matches(
                    busca,
                    palavras.keys(),
                    n=1,
                    cutoff=0.85
                )

                if correspondencias:
                    produtos = palavras[correspondencias[0]]

        else:
            produtos = conexao.execute(
                """
                SELECT id, nome, categoria, descricao,
                       preco, disponivel
                FROM produtos
                ORDER BY nome
                """
            ).fetchall()

        return [
            {
                "id": produto["id"],
                "nome": produto["nome"],
                "categoria": produto["categoria"],
                "descricao": produto["descricao"],
                "preco": produto["preco"],
                "disponivel": bool(produto["disponivel"]),
            }
            for produto in produtos
        ]


def buscar_info_empresa():
    """Recupera as informações da empresa no SQLite."""

    with closing(conectar()) as conexao:
        registros = conexao.execute(
            """
            SELECT chave, valor
            FROM informacoes_empresa
            """
        ).fetchall()

        informacoes = {}

        for registro in registros:
            chave = registro["chave"]
            valor = json.loads(registro["valor"])

            informacoes[chave] = valor

        return informacoes
