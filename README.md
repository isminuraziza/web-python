# Praktikum Web Python — Data Mahasiswa

Aplikasi web CRUD sederhana (tambah, lihat, cari, edit, hapus data mahasiswa)
menggunakan **Flask**, **PostgreSQL**, dan **Docker Compose**.

## Struktur Proyek

```
web-python/
├── app.py               # Aplikasi Flask (route & model)
├── templates/           # Template HTML (Jinja2)
│   ├── base.html
│   ├── index.html
│   └── form.html
├── static/style.css     # Styling
├── requirements.txt     # Dependency Python
├── Dockerfile           # Resep image aplikasi web
├── docker-compose.yml   # Menjalankan web + database
└── .dockerignore
```

## Menjalankan dengan Docker

```bash
# Build & jalankan (di background)
docker compose up -d --build

# Buka di browser
http://localhost:3000
```

Perintah berguna:

| Perintah | Fungsi |
|---|---|
| `docker compose ps` | Lihat container yang berjalan |
| `docker compose logs -f web` | Lihat log aplikasi |
| `docker compose exec db psql -U praktikum -d praktikum_db` | Masuk ke database |
| `docker compose down` | Hentikan container |
| `docker compose down -v` | Hentikan + hapus data database |

## Menjalankan tanpa Docker (opsional)

Tanpa `DATABASE_URL`, aplikasi otomatis memakai SQLite lokal.

```bash
python3 -m venv venv
source venv/bin/activate      # Windows: venv\Scripts\activate
pip install -r requirements.txt
python app.py                 # buka http://localhost:3000
```

## Endpoint

| Method | URL | Keterangan |
|---|---|---|
| GET | `/` | Daftar mahasiswa (+ pencarian `?q=`) |
| GET/POST | `/tambah` | Tambah data |
| GET/POST | `/edit/<id>` | Edit data |
| POST | `/hapus/<id>` | Hapus data |
| GET | `/health` | Cek status aplikasi |

## Tugas Latihan

1. Tambahkan kolom `angkatan` (tahun masuk) pada model dan form.
2. Tambahkan pagination pada halaman daftar.
3. Ganti database ke MySQL dengan mengubah `docker-compose.yml` dan `requirements.txt`.
