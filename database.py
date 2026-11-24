
import sqlite3


# Nome do arquivo do banco de dados
DB_NAME = "investe_plus.db"


def conectar():
    conexao = sqlite3.connect(DB_NAME)
    conexao.row_factory = sqlite3.Row
    return conexao


def criar_tabela():
    conexao = conectar()

    conexao.execute("""
        CREATE TABLE IF NOT EXISTS simulacoes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nome TEXT NOT NULL,
            aporte_inicial REAL NOT NULL,
            aporte_mensal REAL NOT NULL,
            taxa REAL NOT NULL,
            periodicidade TEXT NOT NULL,
            periodo INTEGER NOT NULL,
            unidade_periodo TEXT NOT NULL,
            total_investido REAL NOT NULL,
            juros_acumulados REAL NOT NULL,
            patrimonio_final REAL NOT NULL
        )
    """)

    conexao.commit()
    conexao.close()


def salvar_simulacao(dados):
    conexao = conectar()

    conexao.execute("""
        INSERT INTO simulacoes (
            nome,
            aporte_inicial,
            aporte_mensal,
            taxa,
            periodicidade,
            periodo,
            unidade_periodo,
            total_investido,
            juros_acumulados,
            patrimonio_final
        )
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
    """, (
        dados["nome"],
        dados["aporte_inicial"],
        dados["aporte_mensal"],
        dados["taxa"],
        dados["periodicidade"],
        dados["periodo"],
        dados["unidade_periodo"],
        dados["total_investido"],
        dados["juros_acumulados"],
        dados["patrimonio_final"]
    ))

    conexao.commit()
    conexao.close()


def listar_simulacoes():
    conexao = conectar()

    simulacoes = conexao.execute("""
        SELECT * FROM simulacoes
        ORDER BY id DESC
    """).fetchall()

    conexao.close()

    return [dict(simulacao) for simulacao in simulacoes]


def atualizar_simulacao(id, dados):
    conexao = conectar()

    conexao.execute("""
        UPDATE simulacoes
        SET nome = ?
        WHERE id = ?
    """, (dados["nome"], id))

    conexao.commit()
    conexao.close()


def excluir_simulacao(id):
    conexao = conectar()

    conexao.execute("""
        DELETE FROM simulacoes
        WHERE id = ?
    """, (id,))

    conexao.commit()
    conexao.close()
