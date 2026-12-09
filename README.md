# 🎯 Customer Segmentation Analytics Dashboard

[![Streamlit App](https://static.streamlit.io/badges/streamlit_badge_black_white.svg)](https://absd-customer-seg.streamlit.app/)

- **🌐 Versi Awal (v1 — `main`):** [https://absd-customer-seg.streamlit.app/](https://absd-customer-seg.streamlit.app/)
- **🌐 Versi Penugasan 2 (v2 — `feat/storytelling-with-data-refactor`):** [https://customer-seg-after.streamlit.app/](https://customer-seg-after.streamlit.app/)
- **🚀 Versi UAS Final (v3 — `feat/uas-final-refactor`):** Arsitektur 4-Tab Bisnis & Operasional + 4 KPI Hybrid + Dual-Theme WCAG AA (dengan bukti uji inferensia lengkap di `docs/uas/`).

Proyek ini adalah implementasi *end-to-end* segmentasi pelanggan menggunakan **K-Means Clustering (K = 4)** yang dioptimasi dengan **Robust Scaling** dan **Principal Component Analysis (PCA)** pada 21 fitur perilaku dan demografi (`N = 2.213` pelanggan valid setelah pembersihan data kosong dan 3 outlier ekstrem).

## ✨ Arsitektur 4 Tab Dashboard (Berorientasi Keputusan Bisnis)

Aplikasi Streamlit (`streamlit_app/app.py`) dilengkapi **Dual-Theme Toggle (Mode Gelap & Mode Terang WCAG AA)** dengan palet ramah buta warna (*colorblind-safe*) serta terbagi ke dalam 4 tab non-tumpang-tindih:

1. **Tab 1 — Ringkasan Eksekutif *(Makro & KPI)*:** 4 KPI Hybrid (Total Pendapatan `\$1.34M` / `68,3%` C1+C2, Pelanggan Valid `2.213`, *Leading Risk* VIP Pasif `55,6%`, *Counter-Metric* Rasio Diskon VIP `8,3%`), kontrol *Sorot Fokus Segmen*, serta 3 visualisasi makro reaktif (populasi, revenue, Value vs Engagement).
2. **Tab 2 — Profil Segmen *(Perilaku, Produk & Demografi)*:** Perbandingan makro antar-segmen (Heatmap 18 fitur berlabel manusiawi + 100% Stacked Bar komposisi kategori produk) serta *drill-down* per segmen (kartu persona, 4 metrik vs global, behavioral & spending bar, histogram usia persentase, *Income Boxplot* bebas outlier ekstrem).
3. **Tab 3 — Rekomendasi Strategis *(Prioritas & Playbook)*:** Matriks prioritas & KPI target, serta *playbook* pemasaran, retensi (termasuk mitigasi *dormancy* merata pada C1 & C2), dan omnichannel per segmen.
4. **Tab 4 — Pemetaan Segmen *(Implementasi Operasional)*:** Formulir pemetaan *centroid* terdekat *real-time* (`RobustScaler → PCA → KMeans`), dilengkapi 4 tombol **Muat Profil Contoh (1-Klik)** serta grafik posisi pelanggan baru di atas sebaran 4 segmen.

> **Analisis Inferensia Lengkap:** Seluruh pengujian statistik (Shapiro-Wilk, Levene, Kruskal-Wallis $\varepsilon^2$, Post-Hoc Mann-Whitney U + Holm-Bonferroni, Chi-Square + Cramér's V, dan Spearman) tersedia pada skrip & laporan di [`docs/uas/`](docs/uas/) agar dashboard tetap berfokus pada keputusan bisnis.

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
    └── tabs/                   # Frontend 4 tab utama: dashboard, profiling, recommendations, predictor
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
