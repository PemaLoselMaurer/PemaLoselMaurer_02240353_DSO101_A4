from flask import Flask, jsonify, request

app = Flask(__name__)

notes = {}
next_id = 1


@app.route("/")
def home():
    return jsonify({"message": "Notes App API", "status": "running"})


@app.route("/notes", methods=["GET"])
def get_notes():
    return jsonify({"notes": list(notes.values())})


@app.route("/notes/<int:note_id>", methods=["GET"])
def get_note(note_id):
    note = notes.get(note_id)
    if note is None:
        return jsonify({"error": "Note not found"}), 404
    return jsonify(note)


@app.route("/notes", methods=["POST"])
def create_note():
    global next_id
    body = request.get_json()
    if not body or not body.get("title") or not body.get("content"):
        return jsonify({"error": "title and content are required"}), 400
    note = {"id": next_id, "title": body["title"], "content": body["content"]}
    notes[next_id] = note
    next_id += 1
    return jsonify(note), 201


@app.route("/notes/<int:note_id>", methods=["DELETE"])
def delete_note(note_id):
    note = notes.pop(note_id, None)
    if note is None:
        return jsonify({"error": "Note not found"}), 404
    return jsonify({"message": f"Note {note_id} deleted"})


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
