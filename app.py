from flask import Flask, render_template, request, jsonify, send_from_directory, abort
from pathlib import Path

app = Flask(__name__)
BASE_DIR = Path(__file__).resolve().parent
MEDIA_DIR = BASE_DIR / "static" / "media"

ANSWERS = {
    "task1": "original",
    "task2": "arka_n",
    "task3": "bandung",
    "task4": "RAVEN{arka_n_bandung}",
}

@app.get("/")
def index():
    return render_template("index.html")

@app.get("/media/<variant>/<filename>")
def media(variant, filename):
    if variant not in {"preview", "original"} or filename != "IMG_047.jpg":
        abort(404)
    return send_from_directory(MEDIA_DIR / variant, filename)

@app.post("/api/answer")
def check_answer():
    data = request.get_json(silent=True) or {}
    task = str(data.get("task", ""))
    answer = str(data.get("answer", "")).strip()
    expected = ANSWERS.get(task)
    if expected is None:
        return jsonify(ok=False, message="Task tidak ditemukan."), 400
    if answer.casefold() == expected.casefold():
        return jsonify(ok=True, message="Benar. Bukti berikutnya terbuka.")
    return jsonify(ok=False, message="Belum tepat. Periksa lagi bukti yang tersedia.")

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=True)