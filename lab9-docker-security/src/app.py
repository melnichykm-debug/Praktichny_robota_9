from flask import Flask, jsonify

app = Flask(__name__)

students = [
    {"id": 1, "name": "Ivan Petrenko", "group": "KI-21", "average_grade": 86},
    {"id": 2, "name": "Olena Kovalenko", "group": "KI-21", "average_grade": 91},
    {"id": 3, "name": "Andrii Shevchenko", "group": "KI-22", "average_grade": 78},
]

@app.route("/", methods=["GET"])
def index():
    return jsonify({
        "message": "Laboratory work 9: Docker security for digital dean office API",
        "security": [
            "container runs without root privileges",
            "resources can be limited with --memory and --cpus",
            "image can be scanned with Docker Scout or Trivy"
        ],
        "endpoints": ["/health", "/students"]
    })

@app.route("/health", methods=["GET"])
def health():
    return jsonify({"status": "ok"})

@app.route("/students", methods=["GET"])
def get_students():
    return jsonify({"students": students})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
