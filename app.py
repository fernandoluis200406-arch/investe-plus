
from flask import Flask, render_template, request, jsonify

from calculator import calcular_juros_compostos

from database import (
    criar_tabela,
    salvar_simulacao,
    listar_simulacoes,
    atualizar_simulacao,
    excluir_simulacao
)

app = Flask(__name__)

# Cria a tabela ao iniciar a aplicação
criar_tabela()


@app.route("/")
def inicio():
    return render_template("index.html")


# CALCULADORA
@app.route("/calcular", methods=["POST"])
def calcular():
    try:
        dados = request.get_json()

        resultado = calcular_juros_compostos(
            aporte_inicial=float(dados["aporte_inicial"]),
            aporte_mensal=float(dados["aporte_mensal"]),
            taxa=float(dados["taxa"]),
            periodicidade=dados["periodicidade"],
            periodo=int(dados["periodo"]),
            unidade_periodo=dados["unidade_periodo"]
        )

        return jsonify(resultado)

    except (ValueError, TypeError, KeyError) as erro:
        return jsonify({"erro": str(erro)}), 400


# CREATE: SALVAR SIMULAÇÃO
@app.route("/simulacoes", methods=["POST"])
def criar_simulacao():
    try:
        dados = request.get_json()

        if not dados or not dados.get("nome", "").strip():
            return jsonify({"erro": "Informe um nome para a simulação."}), 400

        resultado = calcular_juros_compostos(
            aporte_inicial=float(dados["aporte_inicial"]),
            aporte_mensal=float(dados["aporte_mensal"]),
            taxa=float(dados["taxa"]),
            periodicidade=dados["periodicidade"],
            periodo=int(dados["periodo"]),
            unidade_periodo=dados["unidade_periodo"]
        )

        simulacao = {
            "nome": dados["nome"].strip(),
            "aporte_inicial": float(dados["aporte_inicial"]),
            "aporte_mensal": float(dados["aporte_mensal"]),
            "taxa": float(dados["taxa"]),
            "periodicidade": dados["periodicidade"],
            "periodo": int(dados["periodo"]),
            "unidade_periodo": dados["unidade_periodo"],
            "total_investido": resultado["total_investido"],
            "juros_acumulados": resultado["juros_acumulados"],
            "patrimonio_final": resultado["patrimonio_final"]
        }

        salvar_simulacao(simulacao)

        return jsonify({"mensagem": "Simulação salva com sucesso!"}), 201

    except (ValueError, TypeError, KeyError) as erro:
        return jsonify({"erro": str(erro)}), 400


# READ: LISTAR SIMULAÇÕES
@app.route("/simulacoes", methods=["GET"])
def consultar_simulacoes():
    return jsonify(listar_simulacoes())


# UPDATE: EDITAR SIMULAÇÃO
@app.route("/simulacoes/<int:id>", methods=["PUT"])
def editar_simulacao(id):
    try:
        dados = request.get_json()

        if not dados or not dados.get("nome", "").strip():
            return jsonify({"erro": "Informe um nome válido."}), 400

        atualizar_simulacao(id, dados)

        return jsonify({"mensagem": "Simulação atualizada com sucesso!"})

    except (ValueError, TypeError, KeyError) as erro:
        return jsonify({"erro": str(erro)}), 400


# DELETE: EXCLUIR SIMULAÇÃO
@app.route("/simulacoes/<int:id>", methods=["DELETE"])
def remover_simulacao(id):
    excluir_simulacao(id)

    return jsonify({"mensagem": "Simulação excluída com sucesso!"})


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=False)
