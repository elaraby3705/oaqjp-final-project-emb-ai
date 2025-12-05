# server.py
from flask import Flask, request, jsonify

app = Flask(__name__)

@app.route('/health', methods=['GET'])
def health():
    return jsonify({"status": "ok"}), 200

@app.route('/predict', methods=['POST'])
def predict():
    data = request.get_json(silent=True) or {}
    text = data.get('text') if isinstance(data, dict) else None
    if not text or not isinstance(text, str) or not text.strip():
        return jsonify({"error": "Text field cannot be blank.", "status_code": 400}), 400
    # Placeholder prediction (replace with real model call)
    return jsonify({
        "dominant_emotion": "joy",
        "dominant_confidence": 0.95,
        "all_emotions": {"joy": 0.95, "sadness": 0.03, "anger": 0.02}
    })

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)



