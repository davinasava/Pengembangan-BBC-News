import streamlit as st
import joblib
from pathlib import Path

st.set_page_config(
    page_title="BBC News Classifier",
    page_icon="📰",
    layout="centered"
)

MODEL_PATH = Path(__file__).parent / "bbc_news_linear_svm_tuned.joblib"

st.title("📰 BBC News Classifier")
st.caption("Klasifikasi teks berita menggunakan Word + Character TF-IDF dan Linear SVM.")

@st.cache_resource
def load_model():
    return joblib.load(MODEL_PATH)

if not MODEL_PATH.exists():
    st.error(
        "File model belum ditemukan. Jalankan notebook BBC_News_Train_Enhanced "
        "sampai bagian 'Simpan Model', lalu letakkan file "
        "'bbc_news_linear_svm_tuned.joblib' satu folder dengan app.py."
    )
    st.stop()

try:
    model = load_model()
except Exception as exc:
    st.error(f"Model gagal dimuat: {exc}")
    st.stop()

st.subheader("Masukkan teks berita")
news_text = st.text_area(
    "Teks berita",
    height=230,
    placeholder="Tempelkan isi berita berbahasa Inggris di sini..."
)

if st.button("Prediksi Kategori", type="primary", use_container_width=True):
    if not news_text.strip():
        st.warning("Masukkan teks berita terlebih dahulu.")
    else:
        prediction = model.predict([news_text.strip()])[0]
        st.success("Prediksi berhasil dilakukan.")
        st.markdown("### Kategori berita")
        st.title(str(prediction))

st.divider()
st.caption("Model: Tuned Linear SVM • Fitur: Word + Character TF-IDF")
