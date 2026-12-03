import sqlite3
from pathlib import Path
import json
from contextlib import closing

from database.delivery_data import (
    CARDAPIO,
    PEDIDOS,
    INFO_EMPRESA,
)

# Diretório onde este arquivo Python está localizado
PASTA_DATABASE = Path(__file__).resolve().parent

# Caminho do arquivo SQLite
CAMINHO_BANCO = PASTA_DATABASE / "atendeai.db"

def conectar():
    """Abre uma conexão com o banco SQLite."""

    conexao = sqlite3.connect(CAMINHO_BANCO)

    # Permite acessar as colunas pelo nome
    conexao.row_factory = sqlite3.Row

    # Habilita a verificação de chaves estrangeiras
    conexao.execute("PRAGMA foreign_keys = ON")

    return conexao

def criar_tabelas():
    """Cria as tabelas do banco de dados."""

    with conectar() as conexao:
        conexao.executescript("""
            CREATE TABLE IF NOT EXISTS produtos (
                id TEXT PRIMARY KEY,
                nome TEXT NOT NULL,
                categoria TEXT NOT NULL,
                descricao TEXT,
                preco REAL NOT NULL,
                disponivel INTEGER NOT NULL
            );

            CREATE TABLE IF NOT EXISTS pedidos (
                pedido_id TEXT PRIMARY KEY,
                cliente TEXT NOT NULL,
                total REAL NOT NULL,
                status TEXT NOT NULL,
                previsao_entrega TEXT
            );

            CREATE TABLE IF NOT EXISTS itens_pedido (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                pedido_id TEXT NOT NULL,
                produto_id TEXT NOT NULL,
                quantidade INTEGER NOT NULL DEFAULT 1,

                FOREIGN KEY (pedido_id)
                    REFERENCES pedidos(pedido_id),

                FOREIGN KEY (produto_id)
                    REFERENCES produtos(id)
            );

            CREATE TABLE IF NOT EXISTS informacoes_empresa (
                chave TEXT PRIMARY KEY,
                valor TEXT NOT NULL
            );
        """)

    print("Tabelas criadas com sucesso!")


def popular_banco():
    """Importa os dados fictícios para o SQLite."""

    # Garantir que as tabelas existem
    criar_tabelas()

    with closing(conectar()) as conexao:
        # Evitar duplicações ou sobrescrita de dados
        tabelas = (
            "produtos",
            "pedidos",
            "itens_pedido",
            "informacoes_empresa",
        )

        quantidades = [
            conexao.execute(
                f"SELECT COUNT(*) FROM {tabela}"
            ).fetchone()[0]
            for tabela in tabelas
        ]

        if all(quantidades):
            print("Banco já possui dados. Importação ignorada.")
            return

        if any(quantidades):
            raise RuntimeError(
                "Banco parcialmente preenchido. "
                "Verifique os registros antes de importar."
            )

        # Criar mapa de nomes para IDs dos produtos
        ids_produtos = {
            produto["nome"]: produto["id"]
            for produto in CARDAPIO
        }

        with conexao:
            # Inserir os produtos
            for produto in CARDAPIO:
                conexao.execute(
                    """
                    INSERT INTO produtos
                    (id, nome, categoria, descricao,
                     preco, disponivel)
                    VALUES (?, ?, ?, ?, ?, ?)
                    """,
                    (
                        produto["id"],
                        produto["nome"],
                        produto["categoria"],
                        produto["descricao"],
                        produto["preco"],
                        int(produto["disponivel"]),
                    )
                )

            # Inserir pedidos e seus itens
            for pedido_id, pedido in PEDIDOS.items():

                conexao.execute(
                    """
                    INSERT INTO pedidos
                    (pedido_id, cliente, total,
                     status, previsao_entrega)
                    VALUES (?, ?, ?, ?, ?)
                    """,
                    (
                        pedido_id,
                        pedido["cliente"],
                        pedido["total"],
                        pedido["status"],
                        pedido["previsao_entrega"],
                    )
                )

                for nome_produto in pedido["itens"]:
                    produto_id = ids_produtos[nome_produto]

                    conexao.execute(
                        """
                        INSERT INTO itens_pedido
                        (pedido_id, produto_id, quantidade)
                        VALUES (?, ?, ?)
                        """,
                        (pedido_id, produto_id, 1)
                    )

            # Inserir informações da empresa
            for chave, valor in INFO_EMPRESA.items():
                conexao.execute(
                    """
                    INSERT INTO informacoes_empresa
                    (chave, valor)
                    VALUES (?, ?)
                    """,
                    (
                        chave,
                        json.dumps(valor, ensure_ascii=False),
                    )
                )

    print("Dados importados com sucesso!")
