# Gym Member Churn Prediction App

Aplikasi web dashboard manajemen gym untuk memprediksi risiko berhentinya anggota (*churn*) menggunakan model **Random Forest (Scikit-learn)**, backend REST API **FastAPI**, dan frontend **Vue.js**.

## Fitur Utama
- **Prediksi Risiko Churn (`POST /api/predict-churn`)**: Menghitung probabilitas churn dan mengategorikan risiko (*Rendah*, *Sedang*, *Tinggi*) berdasarkan profil dan aktivitas latihan anggota.
- **Deteksi Faktor Pemicu**: Menampilkan penyebab utama risiko churn (seperti rendahnya `Visits_Per_Month`, lamanya jarak sejak `Last_Visit_Date`, atau singkatnya durasi latihan).
- **Dashboard Operasional & Aksi Retensi**: Filter anggota berdasarkan tingkat risiko, kirim penawaran promo retensi secara langsung, serta kelola/hapus riwayat prediksi.

## Struktur Project
```text
gym-churn-predictoin-app/
├── backend/
│   ├── gym_churn_model.joblib   # Model Random Forest hasil ekspor Google Colab
│   ├── main.py                  # Server REST API FastAPI
│   └── requirements.txt         # Dependensi Python
└── frontend/
    ├── src/
    │   └── App.vue              # Antarmuka Dashboard Vue.js
    └── package.json
```

## Prasyarat Versi
- **Python**: 3.13 (disarankan 3.13.18 agar sesuai dengan environment Google Colab)
- **Library ML**: `scikit-learn==1.6.1`, `numpy==2.4.6`, `joblib==1.6.0`
- **Node.js**: versi LTS terbaru (untuk menjalankan Vue.js)

## Cara Menjalankan Aplikasi

### 1. Clone Repository
```bash
git clone [https://github.com/irsyaddhiya/gym-churn-predictoin-app.git](https://github.com/irsyaddhiya/gym-churn-predictoin-app.git)
cd gym-churn-predictoin-app
```

### 2. Jalankan Backend (FastAPI)
Buka terminal pertama dan masuk ke folder `backend`:

```bash
cd backend
py -3.13 -m venv venv
```

Aktifkan virtual environment:
- **Windows (Command Prompt):** `venv\Scripts\activate.bat`
- **Windows (PowerShell):** `.\venv\Scripts\Activate.ps1`
- **macOS / Linux:** `source venv/bin/activate`

Instal dependensi dan jalankan server API:
```bash
python -m pip install -r requirements.txt
python -m uvicorn main:app --reload --port 8000
```
Server backend berjalan di `http://127.0.0.1:8000` (dokumentasi Swagger tersedia di `http://127.0.0.1:8000/docs`).

### 3. Jalankan Frontend (Vue.js)
Buka terminal baru (biarkan terminal backend tetap menyala) dan masuk ke folder `frontend`:

```bash
cd frontend
npm install
npm run dev
```
*(Jika menggunakan PowerShell di Windows dan `npm` diblokir oleh Execution Policy, gunakan `npm.cmd install` dan `npm.cmd run dev`.)*

Buka alamat yang muncul di terminal (biasanya `http://localhost:5173`) melalui browser.
