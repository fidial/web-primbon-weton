from flask import Flask, render_template, request
from datetime import datetime

app = Flask(__name__)

# ===== DATA DASAR =====
hari = ["Senin", "Selasa", "Rabu", "Kamis", "Jumat", "Sabtu", "Minggu"]
pasaran = ["Legi", "Pahing", "Pon", "Wage", "Kliwon"]

neptu_hari = {
    "Senin": 4, "Selasa": 3, "Rabu": 7,
    "Kamis": 8, "Jumat": 6, "Sabtu": 9, "Minggu": 5
}

neptu_pasaran = {
    "Legi": 5, "Pahing": 9, "Pon": 7,
    "Wage": 4, "Kliwon": 8
}

primbon_sifat = {
    7: "Pendiam dan bijaksana",
    8: "Pekerja keras",
    9: "Berwibawa",
    10: "Cerdas dan komunikatif",
    11: "Pemimpin alami",
    12: "Berjiwa sosial",
    13: "Ambisius",
    14: "Stabil dan sabar",
    15: "Kuat mental",
    16: "Bijaksana dan disegani",
    17: "Visioner"
}

# ===== ROUTES =====

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/weton", methods=["GET", "POST"])
def weton():
    hasil = None
    if request.method == "POST":
        tanggal = request.form["tanggal"]
        tgl = datetime.strptime(tanggal, "%Y-%m-%d")

        hari_lahir = hari[tgl.weekday()]
        pasaran_lahir = pasaran[(tgl.toordinal() + 3) % 5]

        neptu = neptu_hari[hari_lahir] + neptu_pasaran[pasaran_lahir]

        hasil = {
            "hari": hari_lahir,
            "pasaran": pasaran_lahir,
            "neptu": neptu
        }

    return render_template("weton.html", hasil=hasil)

@app.route("/primbon", methods=["GET", "POST"])
def primbon():
    sifat = None
    if request.method == "POST":
        neptu = int(request.form["neptu"])
        sifat = primbon_sifat.get(neptu, "Karakter unik dan kompleks")

    return render_template("primbon.html", sifat=sifat)

@app.route("/hari-baik", methods=["GET", "POST"])
def hari_baik():
    rekomendasi = None
    if request.method == "POST":
        kegiatan = request.form["kegiatan"]
        rekomendasi = f"Hari baik untuk {kegiatan} adalah Jumat Kliwon"

    return render_template("hari_baik.html", rekomendasi=rekomendasi)

if __name__ == "__main__":
    app.run(debug=True)
