from flask import Flask, jsonify, request

app = Flask(__name__)

carrinho = []

@app.route("/carrinho", methods=["GET"])
def ver_carrinho():
    return jsonify(carrinho)

@app.route("/carrinho/adicionar", methods=["POST"])
def adicionar():
    item = request.json
    carrinho.append(item)
    return jsonify({"mensagem": "Item adicionado"}), 201

app.run(port=5002)