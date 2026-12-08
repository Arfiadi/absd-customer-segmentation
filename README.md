# 🎯 Customer Segmentation Analytics Dashboard

[![Streamlit App](https://static.streamlit.io/badges/streamlit_badge_black_white.svg)](https://absd-customer-seg.streamlit.app/)

- **🌐 Versi Awal (v1 — `main`):** [https://absd-customer-seg.streamlit.app/](https://absd-customer-seg.streamlit.app/)
- **🌐 Versi Penugasan 2 (v2 — `feat/storytelling-with-data-refactor`):** [https://customer-seg-after.streamlit.app/](https://customer-seg-after.streamlit.app/)
- **🚀 Versi UAS Final (v3 — `feat/uas-final-refactor`):** Arsitektur 5-Tab Beralur Cerita (*Awal → Tengah → Akhir*) + Dual-Theme WCAG AA + Validasi Statistik Inferensia.

Proyek ini adalah implementasi *end-to-end* segmentasi pelanggan menggunakan **K-Means Clustering (K = 4)** yang dioptimasi dengan **Robust Scaling** dan **Principal Component Analysis (PCA)** pada 21 fitur perilaku dan demografi (`N = 2.213` pelanggan valid setelah pembersihan data kosong dan 3 outlier ekstrem).

## ✨ Arsitektur 5 Tab Dashboard (Alur Cerita Data)

Aplikasi Streamlit (`streamlit_app/app.py`) dilengkapi **Dual-Theme Toggle (Mode Gelap & Mode Terang WCAG AA)** dengan palet ramah buta warna (*colorblind-safe*) serta terbagi ke dalam 5 tab progresif:

1. **Tab 1 — Ringkasan Eksekutif (*Awal Cerita*):** Banner *Big Idea* yang dihitung dinamis dari data (`32,4%` pelanggan C1+C2 menyumbang `68,3%` total revenue), KPI makro, kontrol *Sorot Fokus Segmen*, serta visualisasi populasi, revenue, Value vs Engagement, dan komposisi produk.
2. **Tab 2 — Profil Segmen (*Tengah Cerita 1*):** Matriks heatmap berlabel manusiawi dan terkelompok, kartu persona interaktif, perbandingan perilaku & produk vs rata-rata global, histogram usia berbasis persentase, serta *Income Boxplot* bebas outlier ekstrem.
3. **Tab 3 — Validasi Statistik (*Tengah Cerita 2 — Inferensia*):** Uji prasyarat (Shapiro-Wilk & Levene), peringkat *effect size* ($\varepsilon^2$) Kruskal-Wallis, sorotan temuan non-signifikan pada `Recency` ($p = 0{,}956$), eksplorator Post-Hoc Mann-Whitney U (Holm-Bonferroni), uji asosiasi Chi-Square + Cramér's V, dan korelasi Spearman.
4. **Tab 4 — Rekomendasi Strategis (*Akhir Cerita 1*):** Tiga pilar keputusan manajemen, matriks prioritas & KPI target, serta *playbook* pemasaran, retensi (termasuk mitigasi *dormancy* merata pada C1 & C2), dan omnichannel.
5. **Tab 5 — Simulasi Prediksi (*Akhir Cerita 2*):** Formulir inferensi *real-time* (`RobustScaler → PCA → KMeans`), dilengkapi 4 tombol **Muat Profil Contoh (1-Klik)** serta grafik posisi pelanggan baru di atas sebaran 4 segmen.

## 📂 Struktur Direktori Proyek

```text
absd-customer-segmentation/
│
├── requirements.txt            # Dependensi aplikasi & analisis statistik (termasuk scipy)
├── notebook/                   # Eksperimen & pemodelan awal (Jupyter Notebook)
├── data/                       # Dataset mentah (marketing_campaign.csv)
├── docs/
│   ├── streamlit_features.md   # Dokumentasi fitur aplikasi Streamlit v3
│   └── uas/                    # Skrip inferensia, gambar 300-DPI, Laporan UAS, PPT, & Naskah Video
└── streamlit_app/              # Aplikasi Web Streamlit
    ├── app.py                  # Entry point & Dual-Theme Orchestrator
    ├── assets/style.css        # CSS berbasis variabel tema WCAG AA
    ├── config/settings.py      # Token tema, label Indonesia, persona, & preset demo
    ├── data/                   # Dataset untuk aplikasi
    ├── models/                 # Artefak .pkl (robust_scaler, pca_model, kmeans_champion)
    ├── src/                    # Backend: data_loader, inference, statistics, visualizer
    └── tabs/                   # Frontend 5 tab: dashboard, profiling, inference, recommendations, predictor
```

## 🛠️ Instalasi & Cara Menjalankan Aplikasi Lokal

```bash
git clone https://github.com/Arfiadi/absd-customer-segmentation.git
cd absd-customer-segmentation
pip install -r requirements.txt
cd streamlit_app
streamlit run app.py
```

Aplikasi berjalan pada `http://localhost:8501`.

## 🔬 Catatan Metodologi & Tech Stack

- **Pembersihan Data:** `2.240` baris mentah → `24` baris *missing Income* dihapus → `3` outlier ekstrem dihapus (`Year_Birth < 1900` & `Income >= \$600.000`) → **`2.213` pelanggan valid**.
- **Model Champion (Skenario B):** K-Means (`K = 4`), 21 fitur, `RobustScaler` + `PCA` (`Silhouette Score = 0,5012`, `Davies-Bouldin Index = 0,7714`).
- **Tech Stack:** Python 3, Streamlit, Plotly, Scikit-Learn, SciPy, Pandas, NumPy, Joblib, Matplotlib.
