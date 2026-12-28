from flask import Flask, jsonify, request

app = Flask(__name__)
ITEMS = {}
IDENTIFICADOR = "aluno-7202"

@app.after_request
def add_headers(response):
    response.headers["X-Aluno-Id"] = IDENTIFICADOR
    return response

@app.get("/health")
def health():
    return jsonify({"status": "ok", "aluno": IDENTIFICADOR}), 200

@app.put("/items/<int:item_id>")
def put_item(item_id):
    data = request.get_json(silent=True)
    if not isinstance(data, dict) or not data.get("nome"):
        return jsonify({"error": "Campo nome obrigatorio", "item_id": item_id, "aluno": IDENTIFICADOR}), 400
    ITEMS[item_id] = {"id": item_id, "nome": data["nome"]}
    return jsonify(ITEMS[item_id]), 200

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=8080, debug=False)
