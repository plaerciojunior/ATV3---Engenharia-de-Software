from flask import Flask, jsonify, request
import requests

app = Flask(__name__)

# listar produtos
@app.route("/produtos", methods=["GET"])
def produtos():
    res = requests.get("http://localhost:5001/produtos")
    return jsonify(res.json())

# adicionar ao carrinho
@app.route("/comprar/<int:id>", methods=["POST"])
def comprar(id):
    # buscar produtos no catálogo
    res = requests.get("http://localhost:5001/produtos")
    produtos = res.json()

    # procurar produto
    produto = next((p for p in produtos if p["id"] == id), None)

    if not produto:
        return jsonify({"erro": "Produto não encontrado"}), 404

    # enviar produto completo para o carrinho
    requests.post("http://localhost:5002/carrinho/adicionar", json=produto)

    return jsonify({"mensagem": "Produto adicionado ao carrinho"})

# ver carrinho
@app.route("/carrinho", methods=["GET"])
def carrinho():
    res = requests.get("http://localhost:5002/carrinho")
    return jsonify(res.json())

app.run(port=5000)