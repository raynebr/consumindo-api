from flask import Flask, jsonify, request, render_template
from datetime import date
from pathlib import Path
import sqlite3

app = Flask(__name__)

BASE_DIR = Path(__file__).resolve().parent
DATABASE = BASE_DIR / "database" / "db-produtos.db"


def conectar():
    DATABASE.parent.mkdir(exist_ok=True)
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    return conn


def criar_tabela():
    with conectar() as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS produtos (
                idproduto INTEGER PRIMARY KEY AUTOINCREMENT,
                descricao TEXT NOT NULL,
                precocompra REAL NOT NULL,
                precovenda REAL NOT NULL,
                datacriacao TEXT NOT NULL
            )
        """)


@app.get("/")
def inicio():
    return render_template("index.html")


@app.post("/produtos")
def cadastrar():
    dados = request.get_json(silent=True) or {}
    descricao = str(dados.get("descricao", "")).strip()

    try:
        precocompra = float(dados.get("precocompra"))
        precovenda = float(dados.get("precovenda"))
    except (TypeError, ValueError):
        return jsonify({"erro": "Informe preços numéricos válidos."}), 400

    if not descricao:
        return jsonify({"erro": "A descrição é obrigatória."}), 400
    if precocompra < 0 or precovenda < 0:
        return jsonify({"erro": "Os preços não podem ser negativos."}), 400

    with conectar() as conn:
        cursor = conn.execute("""
            INSERT INTO produtos (descricao, precocompra, precovenda, datacriacao)
            VALUES (?, ?, ?, ?)
        """, (descricao, precocompra, precovenda, date.today().isoformat()))
        produto_id = cursor.lastrowid
        produto = conn.execute(
            "SELECT * FROM produtos WHERE idproduto = ?", (produto_id,)
        ).fetchone()

    return jsonify(dict(produto)), 201


@app.get("/produtos")
def listar():
    with conectar() as conn:
        produtos = conn.execute(
            "SELECT * FROM produtos ORDER BY idproduto"
        ).fetchall()
    return jsonify([dict(produto) for produto in produtos]), 200


@app.get("/produtos/<int:produto_id>")
def buscar(produto_id):
    with conectar() as conn:
        produto = conn.execute(
            "SELECT * FROM produtos WHERE idproduto = ?", (produto_id,)
        ).fetchone()

    if produto is None:
        return jsonify({"erro": "Produto não encontrado."}), 404
    return jsonify(dict(produto)), 200


@app.put("/produtos/<int:produto_id>")
def alterar(produto_id):
    dados = request.get_json(silent=True) or {}
    descricao = str(dados.get("descricao", "")).strip()

    try:
        precocompra = float(dados.get("precocompra"))
        precovenda = float(dados.get("precovenda"))
    except (TypeError, ValueError):
        return jsonify({"erro": "Informe descrição e preços numéricos válidos."}), 400

    if not descricao:
        return jsonify({"erro": "A descrição é obrigatória."}), 400
    if precocompra < 0 or precovenda < 0:
        return jsonify({"erro": "Os preços não podem ser negativos."}), 400

    with conectar() as conn:
        existente = conn.execute(
            "SELECT idproduto FROM produtos WHERE idproduto = ?", (produto_id,)
        ).fetchone()
        if existente is None:
            return jsonify({"erro": "Produto não encontrado."}), 404

        conn.execute("""
            UPDATE produtos
            SET descricao = ?, precocompra = ?, precovenda = ?
            WHERE idproduto = ?
        """, (descricao, precocompra, precovenda, produto_id))
        produto = conn.execute(
            "SELECT * FROM produtos WHERE idproduto = ?", (produto_id,)
        ).fetchone()

    return jsonify(dict(produto)), 200


@app.delete("/produtos/<int:produto_id>")
def excluir(produto_id):
    with conectar() as conn:
        cursor = conn.execute(
            "DELETE FROM produtos WHERE idproduto = ?", (produto_id,)
        )
        if cursor.rowcount == 0:
            return jsonify({"erro": "Produto não encontrado."}), 404

    return jsonify({"mensagem": "Produto excluído com sucesso."}), 200


if __name__ == "__main__":
    criar_tabela()
    app.run(debug=True)
