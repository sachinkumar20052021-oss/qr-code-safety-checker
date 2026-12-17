"""Flask web demo for QR Code Safety Checker."""
import json
import os
import tempfile

from flask import Flask, jsonify, render_template, request

from qr_safety_checker import analyze_url, decode_qr, verdict_for, save_local
from datetime import datetime, timezone

app = Flask(__name__)
app.config["MAX_CONTENT_LENGTH"] = 5 * 1024 * 1024  # 5 MB upload limit


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/check-url", methods=["POST"])
def check_url():
    """Analyse a URL typed directly by the user."""
    data = request.get_json(silent=True) or {}
    url = (data.get("url") or "").strip()
    if not url:
        return jsonify({"error": "No URL provided."}), 400

    score, reasons = analyze_url(url)
    verdict = verdict_for(score)

    record = {
        "time": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "url": url,
        "score": score,
        "verdict": verdict,
        "reasons": reasons,
    }
    save_local(record)

    return jsonify(record)


@app.route("/check-qr", methods=["POST"])
def check_qr():
    """Decode a QR image upload and analyse the embedded URL."""
    if "file" not in request.files:
        return jsonify({"error": "No file uploaded."}), 400

    f = request.files["file"]
    if f.filename == "":
        return jsonify({"error": "No file selected."}), 400

    suffix = os.path.splitext(f.filename)[1].lower()
    if suffix not in {".png", ".jpg", ".jpeg", ".bmp", ".webp"}:
        return jsonify({"error": "Unsupported file type. Use PNG, JPG, BMP, or WEBP."}), 400

    with tempfile.NamedTemporaryFile(suffix=suffix, delete=False) as tmp:
        tmp_path = tmp.name
        f.save(tmp_path)

    try:
        url = decode_qr(tmp_path)
    except FileNotFoundError as e:
        os.unlink(tmp_path)
        return jsonify({"error": str(e)}), 400
    finally:
        if os.path.exists(tmp_path):
            os.unlink(tmp_path)

    if not url:
        return jsonify({"error": "No readable QR code found in that image."}), 422

    score, reasons = analyze_url(url)
    verdict = verdict_for(score)

    record = {
        "time": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "url": url,
        "score": score,
        "verdict": verdict,
        "reasons": reasons,
    }
    save_local(record)

    return jsonify(record)


@app.route("/history", methods=["GET"])
def history():
    """Return the last 50 scan records."""
    hist_file = "scan_history.json"
    if not os.path.exists(hist_file):
        return jsonify([])
    with open(hist_file, encoding="utf-8") as fh:
        try:
            records = json.load(fh)
        except json.JSONDecodeError:
            records = []
    return jsonify(records[-50:])


if __name__ == "__main__":
    app.run(debug=True, port=5000)
