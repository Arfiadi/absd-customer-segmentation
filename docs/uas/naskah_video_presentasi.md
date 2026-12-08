# Naskah & Storyboard Video Presentasi UAS (≤ 10 Menit)

- **Judul Presentasi:** Mengubah Data Pelanggan Menjadi Strategi Profit Berbasis Cerita Data & Validasi Statistik
- **Mahasiswa:** Arfi Adi Nugroho (`3324600019`) — 3 STr Sains Data Terapan A, PENS
- **Mata Kuliah:** Presentasi Data dan Storytelling (Dosen: Fitrah Maharani Humaira, S.Si., M.Kom.)
- **Format:** **Hybrid PPT + Live Demo Dashboard Streamlit**
- **Target Durasi:** **8 menit 30 detik** (aman di bawah batas maksimal **10 menit**)

---

## Checklist Persiapan Sebelum Rekam
1. Buka `Presentasi_UAS_Customer_Segmentation.pptx` dalam mode *Slide Show* (resolusi layar 1920×1080, zoom 100%).
2. Di jendela browser terpisah, buka dashboard Streamlit (`http://localhost:8501` atau URL Streamlit Cloud), pastikan berada di **Tab 1 — Ringkasan Eksekutif**, mode awal **Mode Gelap**, dan radio fokus pada **Fokus Mesin Profit (C1 & C2)**.
3. Siapkan OBS Studio / perekam layar dengan *audio input* jernih dan tampilkan wajah (opsional, pojok kanan bawah agar tidak menutupi visual).

---

## Timeline & Storyboard Ringkas

| Waktu | Media | Bagian Cerita | Fokus Penilaian |
| :---: | :--- | :--- | :--- |
| `00:00 – 00:45` | **Slide 1–2** | Pembukaan & *The Big Idea* (Awal Cerita) | Sub-CPMK.5 (Konteks & Hook) |
| `00:45 – 02:15` | **Slide 3–4** | Data (`N = 2.213`) & Evaluasi Penugasan 2 → UAS | Sub-CPMK.4 (4 Prinsip Desain) |
| `02:15 – 03:45` | **Slide 5–6** | Bukti Inferensia (`ε²`, `Recency`, Paradoks Web/Diskon) | Sub-CPMK.5 (Analisis Inferensia) |
| `03:45 – 07:40` | **Slide 7 → Browser Live** | **Live Demo 5 Tab Dashboard** (Toggle Tema, Heatmap, Post-Hoc, Rekomendasi, Preset Prediktor) | Sub-CPMK.4 & Sub-CPMK.5 |
| `07:40 – 08:30` | **Slide 8–9** | Rangkuman Peta Aksi & Penutup | Sub-CPMK.5 (Akhir Cerita) |

---

## Naskah Lisan Lengkap

### [00:00 – 00:45] Pembukaan & Awal Cerita (Slide 1 → Slide 2)
> *(Tampilkan Slide 1)*
> "Assalamualaikum warahmatullahi wabarakatuh. Selamat pagi Bu Fitrah dan teman-teman semua. Saya Arfi Adi Nugroho, NRP `3324600019`, dari kelas 3 STr Sains Data Terapan A. Hari ini saya akan mempresentasikan penyempurnaan dashboard segmentasi pelanggan untuk UAS Presentasi Data dan Storytelling."
>
> *(Pindah ke Slide 2)*
> "Mari mulai dari paradoks bisnis yang paling krusial di dataset ini. Dari total **2.213 pelanggan valid**, hanya **32,4% pelanggan** — yakni **Cluster 1 (*Traditional Affluents*)** dan **Cluster 2 (*Absolute Sultans*)** — yang menyumbang **68,3% total pendapatan**, senilai hampir **\$917 ribu**. Sebaliknya, segmen terbesar kita, **Cluster 0 (*Budget-Conscious Browsers*)**, mencakup **45,9% populasi** tetapi hanya menghasilkan **7,6% pendapatan**. Artinya, strategi promosi satu-untuk-semua berisiko memboroskan anggaran di segmen berdaya beli rendah sekaligus menggerus margin segmen paling menguntungkan."

---

### [00:45 – 02:15] Data, Metodologi & Evaluasi Kritis Penugasan 2 → UAS (Slide 3 → Slide 4)
> *(Pindah ke Slide 3)*
> "Secara metodologi, data mentah berisi `2.240` baris. Setelah menghapus `24` data kosong dan `3` outlier ekstrem — termasuk satu pelanggan berpendapatan tidak wajar `\$666.666` dan usia di atas 110 tahun — tersisa **`2.213` pelanggan valid**. Menggunakan `RobustScaler`, reduksi dimensi `PCA` pada 21 fitur, dan `K-Means` dengan `K = 4`, model memperoleh *Silhouette Score* `0,5012` dan *Davies-Bouldin Index* `0,7714`."
>
> *(Pindah ke Slide 4)*
> "Pada Penugasan 2 sebelumnya, saya telah menerapkan *Storytelling with Data* Bab 1 dan 2 — mengganti *Treemap*, *Bubble*, dan *Snake Plot*. Namun saat diaudit ulang menggunakan 4 prinsip desain **Sub-CPMK.4**, ditemukan sejumlah celah kritis yang kini saya perbaiki untuk UAS:
> 1. **Acceptance (Kredibilitas):** Banner Penugasan 2 keliru menulis bahwa C1 dan C2 menguasai `>80%` pendapatan, padahal angka aktualnya **`68,27%`**. Selain itu, `data_loader.py` sebelumnya belum menyaring 3 outlier ekstrem sehingga grafik *Income Boxplot* tertekan ke bawah. Keduanya kini diperbaiki dan dihitung secara dinamis dari data.
> 2. **Affordances:** Saya menambahkan *strategic color highlighting* agar mata langsung tertuju ke segmen profit, mengganti seluruh judul grafik menjadi *action title*, serta menghilangkan gridlines dan sumbu angka yang redundan.
> 3. **Accessibility:** Kontras teks abu-abu lama terlalu rendah untuk standar WCAG AA, nama fitur masih memakai nama kolom Python seperti `MntWines`, dan histogram usia memakai frekuensi absolut. Kini seluruh label diterjemahkan ke Bahasa Indonesia, histogram usia memakai proporsi persentase, palet warna dibuat *colorblind-safe*, dan tersedia **Dual-Theme Toggle** Mode Gelap serta Mode Terang.
> 4. **Aesthetics:** Tinggi grafik per baris, margin, dan kartu strategi telah diseragamkan agar tidak ada teks terpotong."

---

### [02:15 – 03:45] Bukti Analisis Inferensia (Slide 5 → Slide 6)
> *(Pindah ke Slide 5)*
> "Untuk memastikan keempat segmen ini bukan sekadar kebetulan pengelompokan, saya melakukan uji **analisis inferensia**. Karena seluruh 14 fitur numerik tidak berdistribusi normal (Shapiro-Wilk *p* < 0,001) dan 13 di antaranya tidak homogen (Levene *p* < 0,05), pengujian menggunakan uji non-parametrik **Kruskal-Wallis** dan *effect size* **Epsilon-squared ($\varepsilon^2$)**.
> Hasilnya, `Total_Spent` ($\varepsilon^2 = 0{,}788$) dan `Total_Purchases` ($\varepsilon^2 = 0{,}729$) — yang keduanya merupakan variabel validasi eksternal di luar input PCA — membedakan keempat klaster secara sangat kuat. Namun lihat batang berwarna oranye di paling bawah: **`Recency` atau jeda belanja terakhir tidak berbeda signifikan (*H* = `0,32`, *p* = `0,956`)**! Rata-rata jeda belanja semua segmen sama-sama di kisaran 49 hari. Ini insight bisnis yang sangat penting: **pelanggan VIP C1 dan C2 sama rentannya untuk menjadi pasif (*dormant*) seperti pelanggan lainnya**."
>
> *(Pindah ke Slide 6)*
> "Selanjutnya, korelasi rank Spearman mengungkap paradoks perilaku: tingginya kunjungan website justru berasosiasi negatif dengan total belanja ($\rho = -0{,}476$, *p* < 0,001) karena didominasi *window-shopping* di C0, sedangkan intensitas transaksi diskon tidak berasosiasi signifikan dengan kenaikan total belanja ($\rho = -0{,}015$, *p* = `0,477`). Di sisi kategorik, uji Chi-Square menunjukkan jumlah tanggungan anak berasosiasi cukup kuat dengan segmen (*Cramér's V* = `0,348`, *p* < 0,001). Tentu saja, seluruh temuan ini menyatakan **asosiasi statistik, bukan hubungan sebab-akibat**."

---

### [03:45 – 07:40] LIVE DEMO DASHBOARD STREAMLIT (Slide 7 → Browser)
> *(Tampilkan Slide 7 sekilas sebagai jembatan, lalu alihkan tampilan ke Browser Streamlit)*
> "Sekarang mari kita lihat implementasi langsungnya pada dashboard 5 tab yang disusun mengikuti alur cerita **Awal, Tengah, dan Akhir**."

- **`[03:55 – 04:45]` Tab 1 — Ringkasan Eksekutif (Awal Cerita):**
  > "Di bagian atas kanan tersedia **Dual-Theme Toggle**. Saat saya klik **Mode Terang**, seluruh permukaan aplikasi dan grafik Plotly langsung menyesuaikan dengan kontras WCAG AA yang bersih untuk keperluan laporan cetak; lalu kita kembalikan ke **Mode Gelap** untuk tampilan layar."
  > *(Klik Mode Terang sebentar, tunggu 2 detik, lalu kembalikan ke Mode Gelap)*
  > "Banner *Big Idea* di atas kini otomatis menghitung angka aktual `32,4%` pelanggan menyumbang `68,3%` pendapatan. Di bawahnya ada kontrol **Sorot Fokus Segmen** — secara bawaan menyorot C1 & C2 dan meredupkan C0 serta C3 agar perhatian audiens tidak terpecah. Grafik komposisi produk di kanan bawah juga langsung menyorot bahwa **Wine dan Daging** mendominasi 70% hingga 85% belanja di semua segmen."

- **`[04:45 – 05:35]` Tab 2 — Profil Segmen (Tengah Cerita 1):**
  > *(Klik Tab 2)*
  > "Masuk ke bagian tengah cerita untuk membedah karakteristik tiap segmen. Heatmap makro di atas kini menggunakan label Bahasa Indonesia yang manusiawi dan dikelompokkan per tema. Jika kita pilih **Cluster 2: Absolute Sultans**, seluruh grafik di bawah otomatis menyesuaikan — lihat histogram usia yang kini memakai proporsi persentase dengan garis median, serta *Income Boxplot* di paling bawah yang kini tampil utuh dan proporsional karena anomali `\$666.666` sudah dibersihkan."

- **`[05:35 – 06:25]` Tab 3 — Validasi Statistik (Tengah Cerita 2):**
  > *(Klik Tab 3)*
  > "Tab ketiga menyajikan pembuktian statistik secara ringkas dan visual. Selain peringkat $\varepsilon^2$ yang menyorot temuan `Recency` tidak signifikan, tersedia **Eksplorator Uji Lanjutan (Post-Hoc Mann-Whitney U + Holm-Bonferroni)**. Jika kita pilih `Total Pengeluaran` atau `Transaksi Diskon/Deals`, matriks di kiri dan boxplot di kanan langsung memperlihatkan pasangan klaster mana saja yang berbeda signifikan. Di bagian bawah juga terdapat tabel uji Chi-Square kategorik beserta catatan metodologisnya."

- **`[06:25 – 06:55]` Tab 4 — Rekomendasi Strategis (Akhir Cerita 1):**
  > *(Klik Tab 4)*
  > "Di tahap akhir cerita, seluruh temuan diterjemahkan menjadi tiga pilar keputusan manajemen: melindungi margin C1 & C2 sekaligus memicu *re-engagement* jika `Recency` melewati 45 hari, mengoptimalkan perputaran stok lewat kupon terarah di C3, dan memangkas biaya iklan mahal di C0. Semuanya dirangkum dalam matriks prioritas beserta KPI targetnya."

- **`[06:55 – 07:40]` Tab 5 — Simulasi Prediksi (Akhir Cerita 2):**
  > *(Klik Tab 5)*
  > "Terakhir, agar analisis ini dapat langsung dipakai tim operasional, tersedia fitur **Simulasi Prediksi**. Dengan tombol **Muat Profil Contoh**, saya cukup klik satu kali — misalnya **Profil C2: Sultan** — lalu tekan **Prediksi Segmen Pelanggan**. Pipeline `RobustScaler → PCA → KMeans` langsung mengklasifikasikan pelanggan tersebut ke **Cluster 2: Absolute Sultans**, memetakan posisinya dengan ikon bintang di atas sebaran populasi, dan mencetak rencana tindakan prioritasnya."

---

### [07:40 – 08:30] Penutup & Kesimpulan (Slide 8 → Slide 9)
> *(Kembali ke Slide 8 & 9 di PowerPoint)*
> "Sebagai penutup pada Slide 8, inti cerita data kita jelas: jangan habiskan anggaran untuk membakar diskon bagi semua orang. Fokuskan layanan premium dan pencegahan pasif pada **32,4% segmen atas (C1 & C2)** yang menggerakkan **68,3% pendapatan**, gunakan promo terarah untuk volume di **C3**, dan otomatisasi berbiaya rendah untuk **C0**."
>
> *(Pindah ke Slide 9)*
> "Seluruh kode, skrip uji inferensia, tautan dashboard Streamlit, dan dokumentasi telah saya lampirkan pada Laporan UAS. Terima kasih atas perhatiannya, wassalamualaikum warahmatullahi wabarakatuh."
