from itertools import count
from flask import Flask, jsonify, request

app = Flask(__name__)

reports = []
report_id_counter = count(1)


@app.route("/api/lapor", methods=["POST"])
def lapor():
    """Tambah laporan baru. Tidak pakai login, hanya kirim judul/kategori/lokasi."""
    data = request.get_json(silent=True) or {}
    judul = (data.get("judul") or "").strip()
    kategori = (data.get("kategori") or "").strip()
    lokasi = (data.get("lokasi") or "").strip()

    if not all([judul, kategori, lokasi]):
        return jsonify({"status": "error", "message": "Data tidak lengkap"}), 400

    report = {
        "id": next(report_id_counter),
        "judul": judul,
        "kategori": kategori,
        "lokasi": lokasi,
    }
    reports.append(report)
    return jsonify({"status": "success", "id": report["id"], "report": report})

x
@app.route("/api/lapor", methods=["GET"])
def list_lapor():
    """Ambil semua laporan yang tersimpan."""
    return jsonify(reports)


@app.route("/api/lapor/<int:report_id>", methods=["GET"])
def get_lapor(report_id: int):
    """Ambil satu laporan berdasarkan ID."""
    for report in reports:
        if report["id"] == report_id:
            return jsonify(report)
    return jsonify({"status": "error", "message": "Laporan tidak ditemukan"}), 404


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
