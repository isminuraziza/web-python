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
├── .env.example         # Contoh konfigurasi (di-commit ke git)
├── .env                 # Konfigurasi asli Anda (TIDAK di-commit)
└── .dockerignore
```

## Konfigurasi (.env)

Semua konfigurasi rahasia (password database, secret key, port) disimpan di file
**`.env`**, bukan di dalam `docker-compose.yml`. File `.env` sudah masuk
`.gitignore`, jadi **tidak akan ikut ter-push ke GitHub**.

Yang di-commit hanya **`.env.example`** sebagai contoh/template.

### Langkah setup

1. Salin file contoh menjadi `.env`:

   ```bash
   cp .env.example .env          # Windows (CMD): copy .env.example .env
   ```

2. Buka `.env` lalu ganti nilainya, terutama `SECRET_KEY` dan `POSTGRES_PASSWORD`.
   Untuk membuat secret key acak:

   ```bash
   python3 -c "import secrets; print(secrets.token_hex(32))"
   ```

3. Jalankan aplikasi (lihat bagian berikutnya). Docker Compose otomatis membaca
   file `.env` yang ada di folder yang sama dengan `docker-compose.yml`.

### Daftar variabel

| Variabel | Contoh | Keterangan |
|---|---|---|
| `WEB_PORT` | `3000` | Port di komputer Anda untuk membuka aplikasi (`http://localhost:WEB_PORT`) |
| `SECRET_KEY` | `a1b2c3...` | Kunci rahasia Flask untuk session & flash message. Wajib diganti dengan nilai acak |
| `POSTGRES_USER` | `praktikum` | Username database PostgreSQL |
| `POSTGRES_PASSWORD` | `rahasia123` | Password database PostgreSQL |
| `POSTGRES_DB` | `praktikum_db` | Nama database |

`DATABASE_URL` untuk aplikasi dirakit otomatis di `docker-compose.yml` dari
variabel `POSTGRES_*` di atas, jadi tidak perlu ditulis manual.

> **Catatan:** PostgreSQL hanya memakai `POSTGRES_USER` / `POSTGRES_PASSWORD` /
> `POSTGRES_DB` **saat database pertama kali dibuat**. Jika Anda mengganti nilainya
> setelah container pernah dijalankan, hapus dulu volume lama dengan
> `docker compose down -v` (data di database akan hilang), lalu jalankan ulang.

Untuk mengecek konfigurasi yang terbaca oleh Docker Compose:

```bash
docker compose config
```

## Menjalankan dengan Docker

Pastikan file `.env` sudah dibuat (lihat bagian **Konfigurasi** di atas).

```bash
# Build & jalankan (di background)
docker compose up -d --build

# Buka di browser
http://localhost:3000   # atau sesuai WEB_PORT di .env
```

Perintah berguna:

| Perintah | Fungsi |
|---|---|
| `docker compose ps` | Lihat container yang berjalan |
| `docker compose logs -f web` | Lihat log aplikasi |
| `docker compose exec db psql -U <POSTGRES_USER> -d <POSTGRES_DB>` | Masuk ke database |
| `docker compose down` | Hentikan container |
| `docker compose down -v` | Hentikan + hapus data database |

## Menjalankan tanpa Docker (opsional)

Tanpa `DATABASE_URL`, aplikasi otomatis memakai SQLite lokal (`mahasiswa.db`),
jadi file `.env` tidak diperlukan untuk mode ini.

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
3. Ganti database ke MySQL dengan mengubah `docker-compose.yml`, `.env`, dan `requirements.txt`.
