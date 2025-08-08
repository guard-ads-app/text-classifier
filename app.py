from flask import Flask, request, jsonify
from classifier import classify_text

app = Flask(__name__)

@app.route("/classify", methods=["POST"])
def classify():
    data = request.get_json()
    text = data.get("text", "")
    print("data :", data)
    print("text:", text)
    if not text:
        return jsonify({"error": "No text provided"}), 400
    result = classify_text(text)
    return jsonify(result)

if __name__ == "__main__":
    app.run(debug=True, host='0.0.0.0', port=5000)
