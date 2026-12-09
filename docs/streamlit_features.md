# 📊 Panduan Fitur Aplikasi Streamlit: Customer Segmentation Analytics (Versi UAS)

Aplikasi dashboard ini dirancang berorientasi keputusan bisnis dan operasional dalam **4 tab utama**, memenuhi prinsip desain **Affordances, Accessibility, Aesthetics, dan Acceptance** (Sub-CPMK.4 & Sub-CPMK.5).

> **Catatan Desain:** Validasi statistik inferensia lengkap (`streamlit_app/src/statistics.py` dan `docs/uas/run_inferential_analysis.py`) dipresentasikan di Laporan UAS dan dek PPT agar antarmuka dashboard tetap ringkas bagi pengguna bisnis.

---

## 🎨 Fitur Lintas-Halaman (Global)
- **Dual-Theme Toggle (Mode Gelap / Mode Terang):** Kontrol instan di pojok kanan atas untuk mengganti seluruh antarmuka dan grafik Plotly secara sinkron dengan rasio kontras $\ge$ WCAG AA dan palet *colorblind-safe*.
- **Sidebar Transparansi Model & Data:** Menampilkan arsitektur pipeline, metrik evaluasi (`Silhouette = 0,5012`, `DBI = 0,7714`), dan ringkasan audit pembersihan data (`2.240 → 2.213` baris valid).

---

## 1️⃣ Tab 1: Ringkasan Eksekutif *(Awal Cerita — Makro & KPI)*
- **4 KPI Hybrid (Skala Makro + Aksi):** Total Pendapatan (`$1.34M`, `68,3%` dari C1 & C2), Pelanggan Valid (`2.213`, `32,4%` VIP), VIP Pasif >45 hr (`55,6%` / `399` VIP perlu retensi — *Leading KPI*), dan Rasio Diskon VIP (`8,3%` vs C3 `26,9%` — *Counter-Metric*), seluruhnya ringkas tanpa terpotong dan dilengkapi *tooltip* definisi.
- **Kontrol Sorot Fokus Segmen:** Pengguna dapat menyorot *Mesin Profit (C1 & C2)*, seluruh segmen, atau klaster tunggal dengan *strategic color highlighting*.
- **3 Visualisasi Makro Reaktif:** Horizontal Bar Populasi & Kontribusi Revenue (tanpa gridlines/axis redundan) dan Scatter Value vs Engagement (dengan garis rata-rata global), ketiganya serentak merespons kontrol sorot segmen.

## 2️⃣ Tab 2: Profil Segmen *(Tengah Cerita — Perilaku, Produk & Demografi)*
- **Perbandingan Makro Antar-Segmen:** Heatmap Makro 18 fitur berlabel Bahasa Indonesia manusiawi + 100% Stacked Bar Komposisi Kategori Produk (menyorot dominasi *Wine* & *Daging* di seluruh segmen).
- **Selector Persona Interaktif:** Kartu deskripsi persona dan 4 metrik perbandingan vs rata-rata global (dilengkapi *tooltip* median).
- **Perilaku & Demografi Segmen Terpilih:** Grouped Horizontal Bar kanal pembelian, Grouped Bar belanja per kategori, Histogram Usia berbasis persentase (`histnorm="percent"`) dengan garis median, Bar Pendidikan, serta *Income Boxplot* tersorot yang bebas dari distorsi outlier `\$666.666`.

## 3️⃣ Tab 3: Rekomendasi Strategis *(Akhir Cerita — Prioritas & Playbook)*
- **Matriks Prioritas & KPI Target:** Tabel ringkas alokasi fokus, kanal utama, aksi kunci, dan indikator keberhasilan per segmen.
- **Playbook Rinci per Segmen:** Strategi Pemasaran, Retensi (mencakup mitigasi *dormancy* berbasis `Recency > 45 hari` untuk C1 & C2), dan Pendekatan Omnichannel.

## 4️⃣ Tab 4: Pemetaan Segmen *(Akhir Cerita — Implementasi Operasional)*
- **Tombol Muat Profil Contoh (1-Klik):** Empat tombol preset terverifikasi untuk mengisi seluruh 21 field secara otomatis saat demo atau simulasi cepat.
- **Real-Time Pipeline & Visual Posisi:** Menjalankan `RobustScaler → PCA → KMeans` (jarak *centroid* terdekat), menampilkan ringkasan segmen hasil pemetaan, daftar tindakan prioritas pemasaran, dan grafik posisi pelanggan baru di atas sebaran 4 segmen.
