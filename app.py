import os
from flask import Flask, request, jsonify, render_template
from nlp_engine import NLPEngine

# Configuration
CSV_PATH = os.getenv("DATA_PATH", "data/health_data.csv")
SIMILARITY_THRESHOLD = float(os.getenv("SIMILARITY_THRESHOLD", "0.5"))

app = Flask(__name__)

# Initialize NLPEngine (loads CSV & indexes)
nlp = NLPEngine(csv_path=CSV_PATH, similarity_threshold=SIMILARITY_THRESHOLD)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/api/chat", methods=["POST"])
def chat():
    payload = request.get_json(force=True, silent=True)
    if not payload:
        return jsonify({"error": "Invalid JSON payload"}), 400

    message = payload.get("message", "").strip()
    if not message:
        return jsonify({"error": "Empty message"}), 400

    language = payload.get("language", "auto")
    result = nlp.get_response(message, language=language)
    return jsonify(result), 200

@app.route("/api/languages", methods=["GET"])
def languages():
    langs = [
        {"code": "auto", "name": "Auto Detect"},
        {"code": "en", "name": "English"},
        {"code": "hi", "name": "Hindi"},
        {"code": "ta", "name": "Tamil"},
        {"code": "ml", "name": "Malayalam"},
        {"code": "kn", "name": "Kannada"},
        {"code": "fr", "name": "French"},
    ]
    return jsonify(langs)

@app.route("/health", methods=["GET"])
def health():
    return jsonify({"status": "ASHA Health Chatbot API running", "indexed_languages": list(nlp._vectorizers.keys())})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.getenv("PORT", "5000")), debug=False)
