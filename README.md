# 🛒 E-commerce com Microserviços (Flask)

Este projeto implementa um **e-commerce** utilizando o conceito de **arquitetura de microserviços**, onde cada serviço é independente e se comunica via HTTP.

---

## 📌 Tecnologias utilizadas

* Python
* Flask
* Requests

---

## 🧱 Arquitetura do Sistema

O sistema é composto por **3 microserviços**:

### 🔹 1. Serviço de Catálogo (porta 5001)

Responsável por disponibilizar os produtos.

* `GET /produtos` → retorna a lista de produtos

---

### 🔹 2. Serviço de Carrinho (porta 5002)

Responsável por armazenar os itens adicionados.

* `GET /carrinho` → lista os itens do carrinho
* `POST /carrinho/adicionar` → adiciona um item ao carrinho

---

### 🔹 3. Serviço Orquestrador (porta 5000)

Responsável por coordenar os outros serviços.

* `GET /produtos` → consulta o catálogo
* `POST /comprar/{id}` → adiciona produto ao carrinho
* `GET /carrinho` → retorna itens do carrinho

---

## 🔗 Fluxo de Funcionamento

1. O cliente solicita a lista de produtos ao **Orquestrador**
2. O Orquestrador consulta o **Catálogo**
3. O cliente solicita a compra informando o ID do produto
4. O Orquestrador valida o produto no Catálogo
5. O produto é enviado ao **Carrinho**
6. O cliente pode visualizar os itens adicionados

---

## 🚀 Como executar o projeto

### 1. Instalar dependências

```bash
pip install flask requests
```

---

### 2. Executar os serviços (em terminais separados)

```bash
python servico_catalogo.py
```

```bash
python servico_carrinho.py
```

```bash
python servico_orquestrador.py
```

---

## 🧪 Testando a aplicação

Você pode utilizar ferramentas como Postman para realizar requisições GET e POST, enquanto o navegador pode ser utilizado para requisições GET.

---

### 📦 Listar produtos

```http
GET http://localhost:5000/produtos
```

---

### 🛒 Adicionar produto ao carrinho

```http
POST http://localhost:5000/comprar/1
```

---

### 📋 Ver carrinho

```http
GET http://localhost:5000/carrinho
```

---

## 📸 Exemplos reais de execução

### 📦 Listando produtos
Requisição realizada no orquestrador para obter os produtos do catálogo:
![Lista de produtos](images/produtos_catalogo.png)

### 🛒 Adicionando produto ao carrinho
Requisição do tipo POST enviada ao orquestrador para adicionar um produto ao carrinho a partir do seu ID.  
O orquestrador consulta o catálogo, valida o produto e encaminha para o serviço de carrinho.

![Adicionar produto 1](images/adicionar_produto1.png)

<br>

![Adicionar produto 2](images/adicionar_produto5.png)

### 📋 Visualização do carrinho
Requisição realizada no orquestrador para visualizar os itens adicionados ao carrinho.  
O orquestrador consulta o microserviço de carrinho e retorna os produtos armazenados.
![Carrinho](images/carrinho.png)

---

## 💡 Observações

* Os dados são armazenados em memória (não persistem após reiniciar)

---

## 👨‍💻 Autor

Projeto desenvolvido para fins acadêmicos por Paulo Laercio de Oliveira Junior
