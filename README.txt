# BBC News Classifier — Website + Streamlit

Paket ini dibuat berdasarkan notebook `BBC_News_Train_Enhanced`.

## Isi folder
- `index.html`: halaman website utama.
- `app.py`: aplikasi klasifikasi berita dengan Streamlit.
- `requirements.txt`: library yang diperlukan.
- `bbc_news_linear_svm_tuned.joblib`: file model hasil training (harus dibuat dari notebook).

## 1. Buat file model
1. Jalankan notebook `BBC_News_Train_Enhanced` sampai bagian **13. Simpan Model**.
2. Unduh file `bbc_news_linear_svm_tuned.joblib`.
3. Letakkan file tersebut di folder yang sama dengan `app.py`.

## 2. Jalankan Streamlit di komputer
Buka terminal pada folder ini, lalu jalankan:

```bash
pip install -r requirements.txt
streamlit run app.py
```

Streamlit biasanya terbuka di `http://localhost:8501`.

## 3. Deploy agar dapat diakses online
1. Upload `app.py`, `requirements.txt`, dan `bbc_news_linear_svm_tuned.joblib` ke satu repository GitHub.
2. Buka https://share.streamlit.io/ dan masuk menggunakan akun GitHub.
3. Pilih repository, branch, dan file utama `app.py`.
4. Deploy aplikasi dan salin URL Streamlit yang diberikan.

## 4. Hubungkan website dengan Streamlit
1. Buka `index.html` menggunakan editor teks.
2. Cari bagian `const STREAMLIT_URL = ...`.
3. Ganti alamat contoh tersebut dengan URL Streamlit hasil deployment, misalnya `https://nama-aplikasi.streamlit.app`.
4. Simpan `index.html`. Tombol **Buka Aplikasi Streamlit** akan mengarah ke aplikasi tersebut.

Catatan: `index.html` adalah halaman depan yang membuka aplikasi Streamlit melalui tautan. Agar website dan aplikasi dapat diakses publik, hosting halaman HTML dan deployment Streamlit perlu dilakukan. File model tidak dapat dibuat dari notebook sebelum notebook dijalankan dengan dataset.
