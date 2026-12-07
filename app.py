"""
Aplikasi Web Sederhana - Data Mahasiswa (CRUD)
Praktikum: Flask + PostgreSQL + Docker
"""
import os

from flask import Flask, flash, redirect, render_template, request, url_for
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)
app.config["SECRET_KEY"] = os.getenv("SECRET_KEY", "rahasia-praktikum")
# Jika DATABASE_URL tidak diset, pakai SQLite lokal (untuk dijalankan tanpa Docker)
app.config["SQLALCHEMY_DATABASE_URI"] = os.getenv("DATABASE_URL", "sqlite:///mahasiswa.db")

db = SQLAlchemy(app)


class Mahasiswa(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    nim = db.Column(db.String(20), unique=True, nullable=False)
    nama = db.Column(db.String(100), nullable=False)
    jurusan = db.Column(db.String(100), nullable=False)


with app.app_context():
    db.create_all()


@app.route("/")
def index():
    keyword = request.args.get("q", "").strip()
    query = Mahasiswa.query
    if keyword:
        like = f"%{keyword}%"
        query = query.filter(
            db.or_(Mahasiswa.nama.ilike(like), Mahasiswa.nim.ilike(like), Mahasiswa.jurusan.ilike(like))
        )
    data = query.order_by(Mahasiswa.id).all()
    return render_template("index.html", data=data, keyword=keyword)


def _validasi(form):
    nim = form.get("nim", "").strip()
    nama = form.get("nama", "").strip()
    jurusan = form.get("jurusan", "").strip()
    if not (nim and nama and jurusan):
        return None, "Semua field wajib diisi."
    return {"nim": nim, "nama": nama, "jurusan": jurusan}, None


@app.route("/tambah", methods=["GET", "POST"])
def tambah():
    if request.method == "POST":
        data, error = _validasi(request.form)
        if error:
            flash(error, "error")
        elif Mahasiswa.query.filter_by(nim=data["nim"]).first():
            flash("NIM sudah terdaftar.", "error")
        else:
            db.session.add(Mahasiswa(**data))
            db.session.commit()
            flash("Data berhasil ditambahkan.", "success")
            return redirect(url_for("index"))
    return render_template("form.html", mhs=request.form, judul="Tambah Mahasiswa")


@app.route("/edit/<int:id>", methods=["GET", "POST"])
def edit(id):
    mhs = db.get_or_404(Mahasiswa, id)
    if request.method == "POST":
        data, error = _validasi(request.form)
        if error:
            flash(error, "error")
        elif Mahasiswa.query.filter(Mahasiswa.nim == data["nim"], Mahasiswa.id != id).first():
            flash("NIM sudah dipakai mahasiswa lain.", "error")
        else:
            mhs.nim, mhs.nama, mhs.jurusan = data["nim"], data["nama"], data["jurusan"]
            db.session.commit()
            flash("Data berhasil diperbarui.", "success")
            return redirect(url_for("index"))
        return render_template("form.html", mhs=request.form, judul="Edit Mahasiswa")
    return render_template("form.html", mhs=mhs, judul="Edit Mahasiswa")


@app.route("/hapus/<int:id>", methods=["POST"])
def hapus(id):
    mhs = db.get_or_404(Mahasiswa, id)
    db.session.delete(mhs)
    db.session.commit()
    flash("Data berhasil dihapus.", "success")
    return redirect(url_for("index"))


@app.route("/health")
def health():
    return {"status": "ok"}


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=3000, debug=True)
