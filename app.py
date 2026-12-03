from flask import Flask, request

app = Flask(__name__)

VERIFY_TOKEN = "botwhatsapp2026"

@app.route("/", methods=["GET"])
def inicio():
    return "Bot de WhatsApp con IA funcionando 🚀"

@app.route("/webhook", methods=["GET", "POST"])
def webhook():

    if request.method == "GET":
        mode = request.args.get("hub.mode")
        token = request.args.get("hub.verify_token")
        challenge = request.args.get("hub.challenge")

        if mode == "subscribe" and token == VERIFY_TOKEN:
            return challenge, 200
        else:
            return "Token incorrecto", 403

    if request.method == "POST":
        data = request.json
        print("Mensaje recibido:", data)
        return "OK", 200


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
    
