from flask import Flask, jsonify, request

app = Flask(__name__)

docs = {}
next_id = 1
API_KEY = "secret-key-123"


@app.route("/health", methods=["GET"])
def health():
    return jsonify({"status": "ok", "framework": "flask"}), 200


@app.route("/documents", methods=["POST"])
def create_document():
    global next_id
    data = request.get_json(silent=True)
    if not isinstance(data, dict) or not data.get("title") or not data.get("content"):
        return jsonify({"error": "title and content are required"}), 400

    tags = data.get("tags", [])
    if not isinstance(tags, list) or not all(isinstance(t, str) for t in tags):
        return jsonify({"error": "tags must be a list of strings"}), 400

    doc_id = next_id
    next_id += 1
    doc = {
        "id": doc_id,
        "title": data["title"],
        "content": data["content"],
        "tags": tags,
    }
    docs[doc_id] = doc
    return jsonify(doc), 201


@app.route("/documents", methods=["GET"])
def list_documents():
    tag = request.args.get("tag")
    if tag:
        filtered = [d for d in docs.values() if tag.lower() in [t.lower() for t in d["tags"]]]
        return jsonify(filtered), 200
    return jsonify(list(docs.values())), 200


@app.route("/documents/<int:doc_id>", methods=["DELETE"])
def delete_document(doc_id):
    if doc_id not in docs:
        return jsonify({"error": "document not found"}), 404
    deleted = docs.pop(doc_id)
    return jsonify({"deleted": deleted}), 200


@app.route("/predict", methods=["POST"])
def predict():
    key = request.headers.get("x-api-key")
    if key != API_KEY:
        return jsonify({"error": "unauthorized"}), 401

    data = request.get_json(silent=True)
    if not isinstance(data, dict) or not isinstance(data.get("text"), str) or not data["text"].strip():
        return jsonify({"error": "text field is required"}), 400

    text = data["text"]
    score = min(round(len(text.split()) / 10, 2), 1.0)
    return jsonify({"text": text, "relevance_score": score}), 200


if __name__ == "__main__":
    app.run(port=5000, debug=True)
    