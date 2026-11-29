import sqlite3
from pydantic import BaseModel

from fastapi import FastAPI, HTTPException

app = FastAPI()
class CatatanBaru(BaseModel):
    teks: str

DB_FILE = "catatan.db"


def siapkan_tabel():
    conn = sqlite3.connect(DB_FILE)
    cur = conn.cursor()
    cur.execute("""
    CREATE TABLE IF NOT EXISTS catatan (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        teks TEXT NOT NULL
    )
    """)
    conn.commit()
    conn.close()


def db_tambah(teks):
    conn = sqlite3.connect(DB_FILE)
    cur = conn.cursor()
    cur.execute("INSERT INTO catatan (teks) VALUES (?)", (teks,))
    conn.commit()
    id_baru = cur.lastrowid
    conn.close()
    return id_baru


def db_ambil_semua():
    conn = sqlite3.connect(DB_FILE)
    cur = conn.cursor()
    cur.execute("SELECT id, teks FROM catatan")
    hasil = []
    for baris in cur.fetchall():
        hasil.append({"id": baris[0], "teks": baris[1]})
    conn.close()
    return hasil

def db_ambil_satu(id_catatan):
    conn = sqlite3.connect(DB_FILE)
    cur = conn.cursor()
    cur.execute("SELECT id, teks FROM catatan WHERE id = ?", (id_catatan,))
    baris = cur.fetchone()
    conn.close()
    if baris is None:
        return None
    return {"id": baris[0], "teks": baris[1]}


def db_ubah(id_catatan, teks_baru):
    conn = sqlite3.connect(DB_FILE)
    cur = conn.cursor()
    cur.execute("UPDATE catatan SET teks = ? WHERE id = ?", (teks_baru, id_catatan))
    conn.commit()
    jumlah = cur.rowcount
    conn.close()
    return jumlah


def db_hapus(id_catatan):
    conn = sqlite3.connect(DB_FILE)
    cur = conn.cursor()
    cur.execute("DELETE FROM catatan WHERE id = ?", (id_catatan,))
    conn.commit()
    jumlah = cur.rowcount
    conn.close()
    return jumlah

@app.get("/sapa")
def halo():
    return {"pesan": "halo semua"}
@app.get("/tentang")
def tentang():
    return {"nama": "API Catatan", "versi": "1.0"}

@app.get("/catatan")
def lihat_catatan():
    return db_ambil_semua()


@app.post("/catatan")
def tambah_catatan(data: CatatanBaru):
    if not data.teks.strip():
        raise HTTPException(status_code=400,detail="catatan tidak boleh kosong")
    id_baru = db_tambah(data.teks.strip())
    return {"pesan": "tersimpan", "id": id_baru}


@app.put("/catatan/{id_catatan}")
def ubah_catatan(id_catatan: int, data: CatatanBaru):
    if not data.teks.strip():
        raise HTTPException(status_code=400, detail="catatan tidak boleh kosong")
    jumlah = db_ubah(id_catatan, data.teks.strip())
    if jumlah == 0:
        raise HTTPException(status_code=404, detail=f"catatan dengan id {id_catatan} tidak ditemukan")
    return {"pesan": "diubah", "id": id_catatan, "teks_baru": data.teks.strip()}

@app.delete("/catatan/{id_catatan}")
def hapus_catatan(id_catatan: int):
    jumlah = db_hapus(id_catatan)
    if jumlah == 0:
        raise HTTPException(status_code=404, detail=f"catatan dengan id {id_catatan} tidak ditemukan")
    return {"pesan": "catatan dihapus", "id": id_catatan}



siapkan_tabel()