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
