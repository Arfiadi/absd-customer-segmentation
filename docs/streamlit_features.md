# 📊 Panduan Fitur Aplikasi Streamlit: Customer Segmentation Analytics (Versi UAS)

Aplikasi dashboard ini dirancang mengikuti alur cerita data (**Awal → Tengah → Akhir**) dan memenuhi prinsip desain **Affordances, Accessibility, Aesthetics, dan Acceptance** (Sub-CPMK.4 & Sub-CPMK.5).

---

## 🎨 Fitur Lintas-Halaman (Global)
- **Dual-Theme Toggle (Mode Gelap / Mode Terang):** Kontrol instan di pojok kanan atas untuk mengganti seluruh antarmuka dan grafik Plotly secara sinkron dengan rasio kontras $\ge$ WCAG AA dan palet *colorblind-safe*.
- **Sidebar Transparansi Model & Data:** Menampilkan arsitektur pipeline, metrik evaluasi (`Silhouette = 0,5012`, `DBI = 0,7714`), dan ringkasan audit pembersihan data (`2.240 → 2.213` baris valid).

---

## 1️⃣ Tab 1: Ringkasan Eksekutif *(Awal Cerita)*
- **Executive Story (Big Idea) Dinamis:** Dihitung langsung dari data bersih (`32,4%` populasi C1+C2 menghasilkan `68,3%` revenue vs `45,9%` populasi C0 hanya `7,6%` revenue).
- **4 KPI Terstruktur (Lagging, Ratio, Leading Risk, & Counter-Metric):** Kontribusi Mesin Profit C1 & C2 (`68,3%` dari `32,4%` pelanggan), Rasio Belanja VIP vs C0 (`12,7×`, dilengkapi median global `\$397`), Risiko VIP Pasif `Recency > 45 hari` (`55,6%` / `399` VIP), serta Rasio Diskon VIP (`8,3%` vs C3 `26,9%`) — seluruhnya dilengkapi konteks pembanding dan *tooltip* definisi.
- **Kontrol Sorot Fokus Segmen:** Pengguna dapat menyorot *Mesin Profit (C1 & C2)*, seluruh segmen, atau klaster tunggal dengan *strategic color highlighting*.
- **4 Visualisasi Bersih:** Horizontal Bar Populasi & Kontribusi Revenue (tanpa gridlines/axis redundan), Scatter Value vs Engagement (dengan garis rata-rata global), dan 100% Stacked Bar komposisi produk (menyorot *Wine* & *Daging*).

## 2️⃣ Tab 2: Profil Segmen *(Tengah Cerita — Eksplorasi)*
- **Heatmap Makro Terkelompok:** Menampilkan 18 fitur dengan label Bahasa Indonesia manusiawi yang dikelompokkan berdasarkan *Belanja*, *Kanal*, *Perilaku & Promo*, dan *Demografi*.
- **Selector Persona Interaktif:** Kartu deskripsi lengkap dan 4 metrik perbandingan vs rata-rata global.
- **Perilaku & Demografi:** Grouped Horizontal Bar kanal pembelian, Grouped Bar belanja per kategori, Histogram Usia berbasis persentase (`histnorm="percent"`) dengan garis median, Bar Pendidikan, serta *Income Boxplot* tersorot yang bebas dari distorsi outlier `\$666.666`.

## 3️⃣ Tab 3: Validasi Statistik *(Tengah Cerita — Inferensia)*
- **Ringkasan Uji Prasyarat:** Membuktikan bahwa `14/14` fitur numerik tidak normal (Shapiro-Wilk) dan `13/14` tidak homogen (Levene) sebagai dasar penggunaan uji non-parametrik.
- **Peringkat Effect Size ($\varepsilon^2$) Kruskal-Wallis:** Memetakan fitur pembeda utama (`Total_Spent`, `MntMeatProducts`, `Total_Purchases`, `Income`) sekaligus menyorot temuan kritis non-signifikan pada **`Recency` ($p = 0{,}956$)**.
- **Eksplorator Post-Hoc Pairwise:** Dropdown fitur interaktif yang menampilkan matriks 4×4 Mann-Whitney U terkoreksi Holm-Bonferroni dan boxplot komparasi distribusi.
- **Uji Asosiasi Kategorik (Chi-Square & Cramér's V):** Dilengkapi simulasi Monte Carlo untuk sel *expected frequency* $< 5$ (`Complain`) serta catatan epistemik (*asosiasi ≠ kausalitas*).

## 4️⃣ Tab 4: Rekomendasi Strategis *(Akhir Cerita — Peta Aksi)*
- **Tiga Pilar Keputusan Manajemen:** Kartu responsif untuk *Lindungi Mesin Profit (C1 & C2)*, *Optimalkan Volume & Stok (C3)*, dan *Efisiensi Biaya Akuisisi (C0)*.
- **Matriks Prioritas & KPI Target:** Tabel ringkas alokasi fokus dan indikator keberhasilan per segmen.
- **Playbook Rinci per Segmen:** Strategi Pemasaran, Retensi (mencakup mitigasi *dormancy* berbasis `Recency > 45 hari` untuk C1 & C2), dan Pendekatan Omnichannel.

## 5️⃣ Tab 5: Simulasi Prediksi *(Akhir Cerita — Implementasi)*
- **Tombol Muat Profil Contoh (1-Klik):** Empat tombol preset terverifikasi untuk mengisi seluruh 21 field secara otomatis saat demo atau simulasi cepat.
- **Real-Time Pipeline & Visual Posisi:** Menjalankan `RobustScaler → PCA → KMeans`, menampilkan kartu profil hasil prediksi, daftar rekomendasi aksi, dan grafik posisi pelanggan baru di atas sebaran 4 segmen.
