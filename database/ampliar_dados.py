import json

from contextlib import closing

from database.sqlite_db import conectar

NOVOS_PRODUTOS = [
    (
        "extra_001",
        "Pizza Pepperoni",
        "Pizza",
        "Pizza com pepperoni e mussarela.",
        54.90,
        1
    ),
    (
        "extra_002",
        "Pizza Vegetariana",
        "Pizza",
        "Pizza com legumes, mussarela e azeitonas.",
        48.90,
        1
    ),
    (
        "extra_003",
        "Pizza Chocolate",
        "Pizza doce",
        "Pizza doce coberta com chocolate.",
        42.90,
        1
    ),
    (
        "extra_004",
        "Suco de Laranja 500 ml",
        "Bebida",
        "Suco de laranja em embalagem de 500 ml.",
        9.90,
        1
    ),
    (
        "extra_005",
        "Água Mineral 500 ml",
        "Bebida",
        "Água mineral sem gás.",
        4.50,
        0
    ),
]


def ampliar_produtos():
    """Adiciona novos produtos sem duplicar registros."""

    with closing(conectar()) as conexao:
        with conexao:
            conexao.executemany(
                """
                INSERT OR IGNORE INTO produtos
                (id, nome, categoria, descricao, preco, disponivel)
                VALUES (?, ?, ?, ?, ?, ?)
                """,
                NOVOS_PRODUTOS
            )

        quantidade = conexao.execute(
            "SELECT COUNT(*) FROM produtos"
        ).fetchone()[0]

    print("Ampliação de produtos concluída!")
    print(f"Total de produtos no banco: {quantidade}")


NOVOS_PEDIDOS = [
    ("1010", "Ana Lima", "Aguardando confirmação", "20:30",
     [("Pizza Pepperoni", 1), ("Suco de Laranja 500 ml", 1)]),

    ("1011", "Bruno Costa", "Em preparo", "20:45",
     [("Pizza Vegetariana", 2)]),

    ("1012", "Carla Souza", "Saiu para entrega", "21:00",
     [("Pizza Chocolate", 1), ("Pizza Pepperoni", 1)]),

    ("1013", "Daniel Rocha", "Entregue", None,
     [("Pizza Pepperoni", 2)]),

    ("1014", "Eduarda Martins", "Cancelado", None,
     [("Pizza Vegetariana", 1)]),

    ("1015", "Felipe Alves", "Em preparo", "21:15",
     [("Pizza Chocolate", 2), ("Suco de Laranja 500 ml", 2)]),

    ("1016", "Gabriela Santos", "Aguardando confirmação", "21:30",
     [("Pizza Pepperoni", 1)]),

    ("1017", "Henrique Oliveira", "Entregue", None,
     [("Pizza Vegetariana", 1), ("Pizza Chocolate", 1)]),

    ("1018", "Isabela Ferreira", "Saiu para entrega", "21:40",
     [("Pizza Pepperoni", 1), ("Suco de Laranja 500 ml", 3)]),

    ("1019", "João Ribeiro", "Em preparo", "21:50",
     [("Pizza Vegetariana", 2), ("Pizza Chocolate", 1)]),

    ("1020", "Larissa Gomes", "Cancelado", None,
     [("Pizza Pepperoni", 1)]),

    ("1021", "Marcos Pereira", "Aguardando confirmação", "22:00",
     [("Pizza Chocolate", 1), ("Suco de Laranja 500 ml", 2)]),
]


NOVOS_PEDIDOS = [
    ("1010", "Ana Lima", "Aguardando confirmação", "20:30",
     [("Pizza Pepperoni", 1), ("Suco de Laranja 500 ml", 1)]),

    ("1011", "Bruno Costa", "Em preparo", "20:45",
     [("Pizza Vegetariana", 2)]),

    ("1012", "Carla Souza", "Saiu para entrega", "21:00",
     [("Pizza Chocolate", 1), ("Pizza Pepperoni", 1)]),

    ("1013", "Daniel Rocha", "Entregue", None,
     [("Pizza Pepperoni", 2)]),

    ("1014", "Eduarda Martins", "Cancelado", None,
     [("Pizza Vegetariana", 1)]),

    ("1015", "Felipe Alves", "Em preparo", "21:15",
     [("Pizza Chocolate", 2), ("Suco de Laranja 500 ml", 2)]),

    ("1016", "Gabriela Santos", "Aguardando confirmação", "21:30",
     [("Pizza Pepperoni", 1)]),

    ("1017", "Henrique Oliveira", "Entregue", None,
     [("Pizza Vegetariana", 1), ("Pizza Chocolate", 1)]),

    ("1018", "Isabela Ferreira", "Saiu para entrega", "21:40",
     [("Pizza Pepperoni", 1), ("Suco de Laranja 500 ml", 3)]),

    ("1019", "João Ribeiro", "Em preparo", "21:50",
     [("Pizza Vegetariana", 2), ("Pizza Chocolate", 1)]),

    ("1020", "Larissa Gomes", "Cancelado", None,
     [("Pizza Pepperoni", 1)]),

    ("1021", "Marcos Pereira", "Aguardando confirmação", "22:00",
     [("Pizza Chocolate", 1), ("Suco de Laranja 500 ml", 2)]),
]


def ampliar_pedidos():
    """Insere novos pedidos e seus respectivos itens."""

    with closing(conectar()) as conexao:
        # Recupera os produtos para relacionar nomes e IDs
        produtos = conexao.execute(
            "SELECT id, nome, preco FROM produtos"
        ).fetchall()

        mapa_produtos = {
            produto["nome"]: produto
            for produto in produtos
        }

        inseridos = 0

        with conexao:
            for pedido_id, cliente, status, previsao, itens in NOVOS_PEDIDOS:

                # Evita inserir novamente um pedido existente
                existente = conexao.execute(
                    "SELECT 1 FROM pedidos WHERE pedido_id = ?",
                    (pedido_id,)
                ).fetchone()

                if existente:
                    continue

                # Calcula o total usando preços do banco
                total = 0

                for nome, quantidade in itens:
                    if nome not in mapa_produtos:
                        raise ValueError(
                            f"Produto não encontrado: {nome}"
                        )

                    total += mapa_produtos[nome]["preco"] * quantidade

                total = round(total, 2)

                conexao.execute(
                    """
                    INSERT INTO pedidos
                    (pedido_id, cliente, total, status, previsao_entrega)
                    VALUES (?, ?, ?, ?, ?)
                    """,
                    (pedido_id, cliente, total, status, previsao)
                )

                for nome, quantidade in itens:
                    produto_id = mapa_produtos[nome]["id"]

                    conexao.execute(
                        """
                        INSERT INTO itens_pedido
                        (pedido_id, produto_id, quantidade)
                        VALUES (?, ?, ?)
                        """,
                        (pedido_id, produto_id, quantidade)
                    )

                inseridos += 1

        total_pedidos = conexao.execute(
            "SELECT COUNT(*) FROM pedidos"
        ).fetchone()[0]

    print(f"Novos pedidos inseridos: {inseridos}")
    print(f"Total de pedidos no banco: {total_pedidos}")  


NOVAS_INFORMACOES = {
    "bairros_atendidos": [
        "Pirituba",
        "Jaraguá",
        "Freguesia do Ó",
        "Brasilândia"
    ],

    "taxas_entrega": {
        "Pirituba": 5.00,
        "Jaraguá": 7.00,
        "Freguesia do Ó": 8.00,
        "Brasilândia": 10.00
    },

    "retirada_no_local": {
        "disponivel": True,
        "taxa": 0,
        "observacao": (
            "O cliente pode retirar o pedido no local "
            "após a confirmação de que está pronto."
        )
    },

    "politica_cancelamento": (
        "O cancelamento pode ser solicitado antes "
        "do início do preparo do pedido. "
        "Após essa etapa, é necessária uma "
        "avaliação da equipe."
    )
}


def ampliar_informacoes_empresa():
    """Adiciona novas informações da pizzaria."""

    with closing(conectar()) as conexao:
        with conexao:
            for chave, valor in NOVAS_INFORMACOES.items():
                conexao.execute(
                    """
                    INSERT OR IGNORE INTO informacoes_empresa
                    (chave, valor)
                    VALUES (?, ?)
                    """,
                    (
                        chave,
                        json.dumps(valor, ensure_ascii=False)
                    )
                )

        quantidade = conexao.execute(
            "SELECT COUNT(*) FROM informacoes_empresa"
        ).fetchone()[0]

    print("Informações da empresa ampliadas!")
    print(f"Total de informações: {quantidade}")
      


if __name__ == "__main__":
    ampliar_produtos()
    ampliar_pedidos()
    ampliar_informacoes_empresa()