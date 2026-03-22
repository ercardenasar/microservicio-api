from flask import Flask, request, jsonify
app = Flask(__name__)

@app.route('/')
def home():
    return jsonify({"Ejercicio 1": "Ruta pricnicpal"})


@app.route('/api/get', methods=['GET'])
def get_info():
    return jsonify({
    "message": "API funcionando",
    "version": "1.0.0"
})

@app.route('/api/login', methods=['POST'])
def login():
    data = request.get_json()
    if not data:
        return jsonify({"error": "Faltan datos o el formato es incorrecto"}), 400

    username = data.get("username")
    password = data.get("password")

    if not username or not password:
        return jsonify({"error": "Faltan credenciales"}), 400
    if username == "admin" and password == "1234":
        return jsonify({
    "message": "Login exitoso",
    "user": username
        })
    else:
        return jsonify({
    "error": "Credenciales incorrectas"
        }), 401

if __name__ == '__main__':
    app.run(debug=True, port=8080)