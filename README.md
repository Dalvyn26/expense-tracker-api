# Personal Expense Tracker API

RESTful API yang dibangun menggunakan **FastAPI**, **SQLite**, dan **SQLAlchemy**. Proyek ini dirancang sebagai sistem pelacakan pengeluaran pribadi dengan fitur autentikasi JWT dan manajemen transaksi yang aman.

## 🚀 Fitur Utama

- **Autentikasi JWT**: Login aman dan perlindungan endpoint menggunakan JSON Web Tokens.
- **Manajemen User**: Registrasi user baru dan profil user.
- **Manajemen Transaksi (CRUD)**:
  - Pencatatan pengeluaran & pemasukan.
  - Update dan penghapusan data transaksi.
  - Filter transaksi berdasarkan kategori atau tipe.
- **Dokumentasi API Otomatis**: Tersedia via Swagger UI (`/docs`) dan Redoc (`/redoc`).

## 🛠️ Tech Stack

- **Framework**: FastAPI
- **Database**: SQLite (SQLAlchemy ORM)
- **Security**: Passlib (Bcrypt) untuk hashing password, Python-Jose untuk JWT.
- **Validation**: Pydantic.

## 📦 Instalasi & Cara Menjalankan

### 1. Clone Repositori
```bash
git clone https://github.com/Dalvyn26/Project-Based---UTS.git
cd expense_tracker
```

### 2. Setup Virtual Environment (Opsional tapi Direkomendasikan)
```bash
python -m venv venv
# Windows
venv\Scripts\activate
# Linux/Mac
source venv/bin/activate
```

### 3. Install Dependensi
```bash
pip install -r requirements.txt
```

### 4. Jalankan Server
```bash
uvicorn main:app --reload
```
Aplikasi akan berjalan di `http://127.0.0.1:8000`.

## 📖 Dokumentasi API

Kunjungi link berikut saat server sedang berjalan:
- **Swagger UI**: [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)
- **Redoc**: [http://127.0.0.1:8000/redoc](http://127.0.0.1:8000/redoc)

## 📁 Struktur Folder
```text
expense_tracker/
├── auth/           # Logika autentikasi dan JWT
├── models/         # Model database (SQLAlchemy)
├── routers/        # Endpoint API
├── schemas/        # Pydantic models (Data validation)
├── database.py     # Konfigurasi database
├── main.py         # Entry point aplikasi
└── requirements.txt # Daftar dependensi
```

---
*Proyek ini merupakan bagian dari tugas **Project Based - UTS Pemrograman Web Lanjutan A**.*
