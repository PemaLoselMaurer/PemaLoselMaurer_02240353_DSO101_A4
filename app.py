from flask import Flask, jsonify

app = Flask(__name__)


@app.route("/")
def home():
    return jsonify({"message": "Hello from Flask CI/CD Pipeline!", "status": "running"})


@app.route("/health")
def health():
    return jsonify({"status": "healthy"})


@app.route("/about")
def about():
    return jsonify({
        "name": "PemaLoselMaurer_02240353_DSO101_A4",
        "version": "1.0.0",
        "description": "Flask app with CI/CD pipeline"
    })


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
