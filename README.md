# API Catatan

API catatan sederhana dengan FastAPI. Data disimpan di SQLite (`catatan.db`),
yang dibuat otomatis saat server pertama kali dijalankan.
Versi API dari aplikasi catatan terminal di repo `catatan-cli`.

## Endpoint

| Metode | Alamat | Fungsi |
|---|---|---|
| GET | `/catatan` | Lihat semua catatan |
| POST | `/catatan?teks=...` | Tambah catatan |
| PUT | `/catatan/{id_catatan}?teks=...` | Ubah catatan |
| DELETE | `/catatan/{id_catatan}` | Hapus catatan |
| GET | `/sapa` | Cek server hidup |
| GET | `/tentang` | Info API |

## Cara menjalankan

Pastikan Python 3 dan Git sudah terpasang.

```powershell
git clone https://github.com/raflia4/catatan-api.git
cd catatan-api
py -m venv venv
venv\Scripts\Activate.ps1
pip install -r requirements.txt
python -m uvicorn main:app --reload
```

Buka `http://127.0.0.1:8000/docs` untuk mencoba semua endpoint.

## Yang dipelajari

FastAPI, metode HTTP (GET, POST, PUT, DELETE), SQLite dan perintah SQL dasar,
`HTTPException`, serta memakai ulang logika dari aplikasi terminal.