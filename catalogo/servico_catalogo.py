from flask import Flask, jsonify

app = Flask(__name__)

produtos = produtos = [
    {"id": 1, "nome": "Notebook Gamer Lenovo LOQ 15IRX9", "preco": 5000},
    {"id": 2, "nome": "Mouse Gamer Redragon Cobra", "preco": 120},
    {"id": 3, "nome": "Teclado Mecânico Gamer Husky", "preco": 189},
    {"id": 4, "nome": "Monitor Gamer 24'' Full HD 144Hz AOC", "preco": 950},
    {"id": 5, "nome": "Headset Gamer HyperX Cloud Stinger", "preco": 250},
    {"id": 6, "nome": "Mousepad Gamer Grande RGB", "preco": 80},
    {"id": 7, "nome": "Cadeira Gamer ThunderX3 EC3", "preco": 1200},
    {"id": 8, "nome": "SSD Kingston 480GB SATA", "preco": 280},
    {"id": 9, "nome": "Placa de Vídeo GTX 1660 Super", "preco": 1800},
    {"id": 10, "nome": "Memória RAM 16GB DDR4 3200MHz", "preco": 320}
]

@app.route('/produtos')
def listar_produtos():
    # Retorna o catálogo dos produtos
    return jsonify(produtos)

if __name__ == "__main__":
    app.run(port=5001)