import os
from typing import Any, Dict, List, Optional

import requests
from flask import Flask, render_template, request

app = Flask(__name__)
app.secret_key = os.getenv("SECRET_KEY", "dev-secret-change-me")

BACKEND_URL = os.getenv("BACKEND_URL", "http://backend-service:5000")


def fetch_reports() -> List[Dict[str, Any]]:
    try:
        resp = requests.get(f"{BACKEND_URL}/api/lapor", timeout=5)
        if resp.ok:
            return resp.json()
    except requests.RequestException:
        return []
    return []


def submit_report(judul: str, kategori: str, lokasi: str) -> Optional[str]:
    try:
        resp = requests.post(
            f"{BACKEND_URL}/api/lapor",
            json={"judul": judul, "kategori": kategori, "lokasi": lokasi},
            timeout=5,
        )
        if resp.ok:
            return None
        return resp.json().get("message", "Gagal mengirim laporan.")
    except requests.RequestException:
        return "Tidak dapat terhubung ke backend."


@app.route("/", methods=["GET", "POST"])
def dashboard():
    error = None
    message = None

    if request.method == "POST":
        judul = request.form.get("judul", "")
        kategori = request.form.get("kategori", "")
        lokasi = request.form.get("lokasi", "")
        error = submit_report(judul, kategori, lokasi)
        if not error:
            message = "Laporan berhasil dikirim."

    laporans = fetch_reports()
    if not laporans and error is None and message is None:
        message = "Belum ada laporan."

    return render_template("dashboard.html", laporans=laporans, error=error, message=message)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
