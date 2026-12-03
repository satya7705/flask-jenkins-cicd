from flask import Flask, jsonify

app = Flask(__name__)

@app.route("/")
def home():
    return "Goodbye from Flask CI/CD Project - v2"

@app.route("/health")
def health():
    return jsonify(status="ok")

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
