# LAPORAN UJIAN AKHIR SEMESTER (UAS)
## Presentasi Data dan Storytelling — Evaluasi, Validasi Inferensia, dan Cerita Data Segmentasi Pelanggan

- **Nama Mahasiswa:** Arfi Adi Nugroho
- **NRP:** `3324600019`
- **Kelas:** 3 STr Sains Data Terapan A
- **Dosen Pengampu:** Fitrah Maharani Humaira, S.Si., M.Kom.
- **Institusi:** Departemen Teknik Informatika dan Komputer — Politeknik Elektronika Negeri Surabaya (PENS)
- **Tahun Akademik:** 2026/2027

---

## BAGIAN 2a — PENDAHULUAN, DATA, ANALISIS INFERENSIA & HASIL DASHBOARD *(POIN 2a)*

### 2a.1 Pendahuluan *(Awal Cerita — Who, What, How & The Big Idea)*
Perusahaan ritel berbasis omnichannel menghadapi persoalan klasik alokasi anggaran pemasaran: seluruh basis pelanggan sering diperlakukan dengan kampanye diskon seragam, padahal kontribusi pendapatan dan sensitivitas harga tiap kelompok pelanggan berbeda tajam. Berdasarkan kerangka *Storytelling with Data (SWD)* Bab 1:
- **Who (Audiens):** Manajemen pemasaran, tim *CRM/Retention*, dan pengambil keputusan bisnis tingkat eksekutif.
- **What (Tindakan yang Diharapkan):** Mengalokasikan ulang anggaran promosi massal ke program retensi bernilai tinggi bagi segmen utama serta mencegah pelanggan VIP menjadi pasif (*dormant*).
- **How (Bukti Pendukung):** Segmentasi pelanggan berbasis *Machine Learning* (*K-Means Clustering*) yang divalidasi dengan uji statistik inferensia non-parametrik (disajikan di laporan dan dek presentasi) serta diimplementasikan melalui dashboard interaktif 4 tab berorientasi keputusan bisnis.

### 2a.1.2 *The Big Idea*
> *"Hanya **32,4% pelanggan** (**C1 Traditional Affluents** & **C2 Absolute Sultans**) yang menyumbang **68,3% total pendapatan (\$917.114)**, sedangkan segmen terbesar **C0 Budget-Conscious Browsers** (**45,9% populasi**) hanya menghasilkan **7,6% pendapatan (\$102.581)** — sehingga subsidi diskon massal harus dialihkan menjadi proteksi margin VIP dan mitigasi jeda belanja merata."*

---

### 2a.2 Data yang Digunakan & Metodologi Pembersihan (`2.240 → 2.213` Baris)

#### Sumber Data & Audit Pembersihan
Dataset berasal dari data kampanye pemasaran pelanggan ritel (`marketing_campaign.csv`, `2.240` baris, `29` kolom asli). Audit kualitas data menghasilkan tahapan pembersihan berikut:
1. **Penghapusan Data Kosong (*Missing Values*):** `24` baris tanpa nilai `Income` dihapus → tersisa `2.216` baris.
2. **Penghapusan Outlier Ekstrem (Parity Notebook `Revisi_ABSD_Customer_segementation.ipynb` Cell 42):**
   - `2` baris anomali tahun lahir (`ID 11004` lahir tahun `1893` / usia 121 thn; `ID 1150` lahir tahun `1899` / usia 115 thn).
   - `1` baris anomali pendapatan ekstrem (`ID 9432` dengan `Income = \$666.666` namun `Total_Spent` hanya `\$62`).
3. **Populasi Analisis Valid:** **`N = 2.213` pelanggan** dengan total akumulasi pengeluaran **`\$1.343.342`**.

#### Ringkasan Pipeline Clustering (Model Champion Skenario B)
- **Fitur:** `21` fitur perilaku belanja, kanal transaksi, respon promo gabungan (`Total_Promos`), dan demografi.
- **Preprocessing:** `RobustScaler` + `PCA` (`2` komponen utama).
- **Algoritma:** `K-Means` dengan `K = 4` (*Silhouette Score* = `0,5012`, *Davies-Bouldin Index* = `0,7714`).

| Cluster | Nama Persona | Pelanggan (`n`) | Populasi (%) | Total Revenue | Revenue (%) | Rata-rata Belanja | Median Belanja | Median Pendapatan |
| :---: | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **C0** | Budget-Conscious Browsers | `1.016` | `45,91%` | `\$102.581` | `7,64%` | `\$100,97` | `\$63,5` | `\$34.733` |
| **C1** | Traditional Affluents | `477` | `21,55%` | `\$551.180` | `41,03%` | `\$1.155,51` | `\$1.105,0` | `\$71.488` |
| **C2** | Absolute Sultans | `240` | `10,85%` | `\$365.934` | `27,24%` | `\$1.524,72` | `\$1.495,0` | `\$77.475` |
| **C3** | Smart Veterans | `480` | `21,69%` | `\$323.647` | `24,09%` | `\$674,26` | `\$590,5` | `\$55.603,5` |

---

### 2a.3 Hasil Analisis Inferensia *(Tengah Cerita — Pembuktian Statistik)*

#### Uji Asumsi Prasyarat
Pengujian terhadap seluruh `14` fitur numerik pada `N = 2.213` menunjukkan:
- **Normalitas (Shapiro-Wilk per klaster):** `14/14` fitur gagal memenuhi asumsi normalitas ($p_{\min} < 10^{-12}$).
- **Homogenitas Varians (Levene's Test):** `13/14` fitur bersifat heteroskedastik ($p < 0{,}05$); hanya `Recency` yang homogen ($F = 0{,}302, p = 0{,}824$).
- **Keputusan Uji:** Digunakan pendekatan non-parametrik **Kruskal-Wallis H-test** + *effect size* **Epsilon-squared ($\varepsilon^2$)** + **Post-Hoc Mann-Whitney U (koreksi Holm-Bonferroni)**, serta **Chi-Square + Cramér's V** untuk fitur kategorik.

#### Hasil Uji Kruskal-Wallis & Peringkat Kekuatan Pembeda ($\varepsilon^2$)

| Fitur | Peran Validasi | Kruskal-Wallis $H$ | $p$-value | $\varepsilon^2$ | Kategori Efek |
| :--- | :--- | :---: | :---: | :---: | :--- |
| Total Pengeluaran (`Total_Spent`) | Validasi Eksternal (di luar PCA) | `1.744,48` | `< 0,001` | `0,788` | Sangat Besar |
| Belanja Daging (`MntMeatProducts`) | Fitur Model (PCA) | `1.678,57` | `< 0,001` | `0,759` | Sangat Besar |
| Total Transaksi (`Total_Purchases`) | Validasi Eksternal (di luar PCA) | `1.612,62` | `< 0,001` | `0,729` | Sangat Besar |
| Transaksi Katalog (`NumCatalogPurchases`) | Fitur Model (PCA) | `1.567,24` | `< 0,001` | `0,708` | Sangat Besar |
| Belanja Wine (`MntWines`) | Fitur Model (PCA) | `1.493,66` | `< 0,001` | `0,675` | Sangat Besar |
| Pendapatan Tahunan (`Income`) | Fitur Model (PCA) | `1.447,84` | `< 0,001` | `0,654` | Sangat Besar |
| Transaksi Toko Fisik (`NumStorePurchases`) | Fitur Model (PCA) | `1.329,61` | `< 0,001` | `0,601` | Sangat Besar |
| Transaksi Website (`NumWebPurchases`) | Fitur Model (PCA) | `1.201,52` | `< 0,001` | `0,543` | Sangat Besar |
| Kunjungan Web / Bulan (`NumWebVisitsMonth`) | Fitur Model (PCA) | `769,06` | `< 0,001` | `0,347` | Besar |
| Transaksi Diskon/Deals (`NumDealsPurchases`) | Fitur Model (PCA) | `671,35` | `< 0,001` | `0,303` | Besar |
| Total Promo Diterima (`Total_Promos`) | Fitur Model (PCA) | `235,29` | `< 0,001` | `0,105` | Sedang |
| Usia (`Age`) | Fitur Model (PCA) | `109,63` | `< 0,001` | `0,048` | Kecil |
| Lama Bergabung (`Customer_Tenure`) | Fitur Model (PCA) | `98,03` | `< 0,001` | `0,043` | Kecil |
| **Jeda Belanja Terakhir (`Recency`)** | Fitur Model (PCA) | **`0,32`** | **`0,956`** | **`0,000`** | **Tidak Signifikan** |

#### Ringkasan Post-Hoc Mann-Whitney U (Holm-Bonferroni)
- Pada `Total_Spent` dan `Income`, **seluruh 6 pasangan klaster (`C0 vs C1` hingga `C2 vs C3`) berbeda sangat signifikan** ($p_{\text{adj}} < 0{,}001$).
- Pada `Total_Purchases`, 5 dari 6 pasangan signifikan; hanya **`C1 vs C2`** yang tidak berbeda signifikan ($p_{\text{adj}} = 0{,}212$, median `19x` vs `20x`), menunjukkan keduanya berbelanja sama aktifnya namun `C2` membelanjakan nilai per keranjang jauh lebih tinggi.
- Pada `NumWebVisitsMonth`, **`C0 vs C3`** tidak berbeda signifikan ($p_{\text{adj}} = 0{,}513$, median sama-sama `7x/bulan`), padahal konversi belanja `C3` jauh lebih tinggi (`\$590,5` vs `\$63,5`).
- Pada **`Recency`**, **0 dari 6 pasangan** berbeda signifikan ($p_{\text{adj}} = 1{,}000$).

#### Uji Asosiasi Kategorik (Chi-Square & Cramér's V) & Korelasi Rank Spearman
- **Chi-Square:**
  - `Total_Children` (Validasi Eksternal): $\chi^2 = 802{,}49, df = 9, p < 0{,}001, V = 0{,}348$ (asosiasi kuat).
  - `Education`: $\chi^2 = 136{,}98, df = 12, p < 0{,}001, V = 0{,}144$ (asosiasi lemah–sedang).
  - `Complain`: $\chi^2 = 4{,}07, df = 3, p_{\text{raw}} = 0{,}254$, *min expected* `2,28 < 5` → diverifikasi simulasi **Monte Carlo 10.000 iterasi** ($p_{\text{MC}} = 0{,}388, V = 0{,}043$, **tidak signifikan**).
  - `Living_With`: $\chi^2 = 2{,}26, df = 3, p = 0{,}519, V = 0{,}032$ (**tidak signifikan**).
- **Korelasi Spearman:** `Total_Purchases` vs `Total_Spent` ($\rho = 0{,}910, p < 0{,}001$), `Income` vs `Total_Spent` ($\rho = 0{,}853, p < 0{,}001$), `Total_Children` vs `Total_Spent` ($\rho = -0{,}484, p < 0{,}001$), **`NumWebVisitsMonth` vs `Total_Spent` ($\rho = -0{,}476, p < 0{,}001$)**, dan **`NumDealsPurchases` vs `Total_Spent` ($\rho = -0{,}015, p = 0{,}477$, tidak signifikan)**.
- **Catatan Epistemik:** Seluruh uji di atas **mengindikasikan asosiasi statistik dan tingkat separabilitas antar-segmen, bukan hubungan sebab-akibat**. Karena klaster dibentuk dari 21 fitur model (*post-selection inference*), variabel di luar input PCA (`Total_Spent`, `Total_Purchases`, `Total_Children`) berperan sebagai validasi eksternal yang lebih objektif.

---

### 2a.4 Hasil Dashboard & Evaluasi 4 Prinsip Desain *(Soal 1 / Sub-CPMK.4: Before vs After)*

#### Jejak Evolusi Tiga Versi Dashboard
- **v1 Awal (`main`):** [`https://absd-customer-seg.streamlit.app/`](https://absd-customer-seg.streamlit.app/) — eksploratori dasar (Treemap, Bubble, Radar, Snake Plot).
- **v2 Penugasan 2 (`feat/storytelling-with-data-refactor`):** [`https://customer-seg-after.streamlit.app/`](https://customer-seg-after.streamlit.app/) — perbaikan berdasarkan *SWD* Bab 1–2 (Banner Big Idea, Horizontal Bar, Scatter 2D, Heatmap).
- **v3 UAS Final (`feat/uas-final-refactor`):** Penyempurnaan menyeluruh berdasarkan *SWD* Bab 3–7, 4 prinsip desain **Sub-CPMK.4**, alur cerita **Sub-CPMK.5**, dan integrasi validasi inferensia.

#### Audit 4 Prinsip Desain Sub-CPMK.4 (v2 Penugasan 2 → v3 UAS)

| Prinsip Desain | Temuan Cacat pada Dashboard v2 (Penugasan 2) | Perbaikan Terverifikasi pada Dashboard v3 (UAS) |
| :--- | :--- | :--- |
| **Affordances** | Warna pelangi seragam tanpa fokus perhatian; judul masih menyebut tipe grafik (`"(Horizontal Bar)"`, `"(100% Stacked)"`); bar populasi tidak urut; gridlines redundan; *Income Boxplot* tidak menyorot klaster aktif. | **Strategic color highlighting** (aksen fokus vs muted slate) + kontrol **Sorot Fokus Segmen**; seluruh judul diubah menjadi *action titles + subtitles*; bar urut menurun + label langsung; gridlines/axis redundan dihapus; *Income Boxplot* menyorot klaster aktif. |
| **Accessibility** | Kontras teks abu-abu `#888` di bawah WCAG AA (~4,2:1); font anotasi `9px`; heatmap memakai nama kolom mentah (`MntWines`, `Kidhome`); histogram usia memakai frekuensi absolut (`N=2.213` vs `N=240`); bahasa campur Indonesia–Inggris. | **Dual-Theme Toggle (Mode Gelap & Terang)** dengan rasio kontras $\ge$ WCAG AA & palet *colorblind-safe* (Okabe-Ito inspired); font minimal `11–12px`; seluruh label dipetakan ke Bahasa Indonesia manusiawi; histogram usia pakai proporsi persentase + garis median. |
| **Aesthetics** | Margin atas grafik dalam 1 baris tidak seragam (`t=50/70/80`); heatmap 18 baris sesak; kartu strategi memakai `height: 260px` tetap yang rawan memotong teks; beberapa grafik Tab 2 belum terdokumentasi di Tugas 2; banner teks panjang membebani ruang layar. | Tinggi & margin grafik diseragamkan per baris; heatmap dikelompokkan tematik (`height=560`); kartu strategi responsif memakai `min-height` & flexbox; banner panjang dipangkas jadi *caption* ringkas; keempat tab berlebar proporsional tanpa awalan angka dan bebas tumpang-tindih. |
| **Acceptance** | **Klaim banner Tugas 2 keliru menyebut `>80%` revenue** (aktual: **`68,27%`**); **`data_loader.py` meloloskan 3 outlier ekstrem (`\$666.666`, usia `121` & `115`)**; KPI awal murni deskriptif tanpa *leading indicator* maupun *counter-metric*; dokumentasi usang. | Angka dihitung **dinamis dari `N = 2.213`**; filter outlier disamakan dengan notebook training; **4 KPI Hybrid Tab 1** (Total Pendapatan `\$1.34M` / `68,3%` C1–C2, Pelanggan Valid `2.213`, *Leading Risk* VIP Pasif `55,6%`, *Counter-Metric* Diskon VIP `8,3%`); uji inferensia ditempatkan di laporan/PPT agar dashboard tetap fokus pada aksi bisnis; **4 Preset Profil (1-klik)**. |

#### Hasil Dashboard 4 Tab Berorientasi Keputusan
1. **Ringkasan Eksekutif *(Makro & KPI)*:** Menyajikan 4 KPI Hybrid (Skala Makro + *Leading Risk* + *Counter-Metric*) lengkap dengan *tooltip* definisi, kontrol sorot segmen, serta 3 grafik makro reaktif (populasi, revenue, Value vs Engagement).
2. **Profil Segmen *(Perilaku, Produk & Demografi)*:** Perbandingan makro (heatmap terkelompok + 100% stacked bar kategori produk), kartu persona, 4 metrik vs global, behavioral & spending bar, histogram usia persentase, serta *Income Boxplot* bersih.
3. **Rekomendasi Strategis *(Prioritas & Playbook)*:** Matriks prioritas & KPI target beserta playbook pemasaran, retensi (termasuk mitigasi *dormancy* `Recency > 45 hari` pada C1 & C2), dan omnichannel per klaster.
4. **Pemetaan Segmen *(Implementasi Operasional)*:** Pemetaan segmen berbasis *centroid* terdekat secara *real-time* (`RobustScaler → PCA → KMeans`), 4 tombol preset 1-klik, dan plot posisi pelanggan baru.

*(Slot Lampiran Screenshot Live Dashboard — Ringkasan Eksekutif, Profil Segmen, Rekomendasi Strategis, Pemetaan Segmen pada dokumen `.docx`)*

---

### 2a.5 Rekomendasi Strategis *(Akhir Cerita)*

1. **Lindungi Mesin Profit (`C1` & `C2` — `32,4%` populasi, `68,3%` revenue):** Fokus pada layanan personal toko fisik, katalog eksklusif, paket bundling Wine & Daging, tanpa diskon massal; aktifkan pengingat proaktif saat `Recency > 45 hari` untuk mencegah pelanggan VIP menjadi pasif.
2. **Optimalkan Volume & Perputaran Stok (`C3` — `21,7%` populasi, `24,1%` revenue):** Manfaatkan responsivitas kupon (`4,34x` deals) untuk mendorong penjualan produk berputar cepat dan paket kebutuhan keluarga dengan remaja.
3. **Efisiensi Biaya Akuisisi (`C0` — `45,9%` populasi, `7,6%` revenue):** Kurangi iklan berbayar mahal karena kunjungan web tinggi (`6,26x/bln`) tidak berbanding lurus dengan belanja ($\rho = -0{,}476$); gunakan otomatisasi email edukatif berbiaya rendah untuk produk esensial.

---

## BAGIAN 2b — LINK DASHBOARD & KETERANGAN TOOLS *(POIN 2b)*
- **Dashboard v1 (Sebelum Perbaikan Penugasan 2):** [https://absd-customer-seg.streamlit.app/](https://absd-customer-seg.streamlit.app/)
- **Dashboard v2 (Perbaikan Penugasan 2 — *SWD* Bab 1–2):** [https://customer-seg-after.streamlit.app/](https://customer-seg-after.streamlit.app/)
- **Dashboard v3 (Perbaikan UAS Final — Branch `feat/uas-final-refactor`):** `[ISI LINK STREAMLIT CLOUD VERSI UAS FINAL SETELAH DEPLOY]`
- **Tools yang Digunakan:** Python `3.13`, **Streamlit** (`1.44+`), **Plotly** (`6.1.1`) untuk visualisasi interaktif, **Scikit-Learn** (`1.7.2`) untuk pipeline `RobustScaler + PCA + K-Means`, **SciPy** (`1.16.3`) untuk seluruh uji statistik inferensia, **Pandas & NumPy** untuk manipulasi data, **Matplotlib** untuk figur publikasi 300-DPI, serta **Streamlit Community Cloud** untuk deployment web.

---

## BAGIAN 2c — LINK VIDEO PRESENTASI (≤ 10 MENIT) *(POIN 2c)*
- **Tautan Video Presentasi:** `[ISI LINK YOUTUBE / GOOGLE DRIVE VIDEO PRESENTASI ANDA]`
- **Format & Durasi Terukur:** **Hybrid PPT Canva (12 Slide) + Live Demo Dashboard 4 Tab**, target durasi `~8 menit 30 detik` (mengikuti alur pada `docs/uas/naskah_video_presentasi.md`).

---

## BAGIAN 2d — PPT / POSTER *(POIN 2d)*
- **Desain PPT Interaktif Canva (12 Slide Executive Light, 16:9):** [`https://canva.link/p1fwe3p4z3vxfmk`](https://canva.link/p1fwe3p4z3vxfmk)
- **Lampiran File Lokal:** File ekspor `.pptx` dari Canva dan salinan cadangan `docs/uas/Presentasi_UAS_Customer_Segmentation.pptx`.

---

## SOAL 3 — REFLEKSI PROYEK KELOMPOK *(JAWABAN SOAL 3a–3e — 30 POIN)*

> *Catatan: Lengkapi bagian 3a–3e di bawah ini sebelum pengumpulan final sesuai proyek kelompok Anda.*

- **3a. Nomor Kelompok & Tema Proyek:**
  `[ISI: Contoh — Kami dari Kelompok ..., mengerjakan tema "..."]`
- **3b. Peran Anda dalam Pengerjaan Tugas Kelompok:**
  `[ISI: Jelaskan kontribusi spesifik Anda, misal: pengolahan data & pemodelan, perancangan visualisasi/dashboard, analisis inferensia, atau penyusunan naskah/draft jurnal.]`
- **3c. Kendala dalam Pengerjaan Tugas Kelompok:**
  `[ISI: Sebutkan kendala teknis (kualitas data, sinkronisasi fitur, deployment) maupun non-teknis (koordinasi jadwal, penyamaan persepsi narasi) serta cara mengatasinya.]`
- **3d. Status Penyusunan Draft Jurnal & Jurnal Tujuan (Beserta Lampiran):**
  - Status penyusunan: `[ISI: Sudah disusun / dalam tahap finalisasi]`
  - Jurnal yang dituju: `[ISI: Nama jurnal tujuan, misal Jurnal Nasional SINTA 2 / Prosiding ...]`
  - Lampiran: `[LAMPIRKAN FILE DRAFT JURNAL BERSAMA PENGUMPULAN UAS]`
- **3e. Kelompok Lain yang Paling Menarik & Lengkap Penjelasannya:**
  - Kelompok & Tema Pilihan: `[ISI: Kelompok ... — Tema "..."]`
  - Alasan (berbasis kriteriaPresentasi Data & Storytelling): `[ISI: Jelaskan kekuatan alur cerita Awal–Tengah–Akhir, kejelasan visualisasi tanpa clutter, ketajaman insight data/inferensia, serta cara penyampaian anggota kelompok tersebut.]`
