# Naskah & Storyboard Video Presentasi UAS (≤ 10 Menit)

- **Judul Presentasi:** Mengubah Data Pelanggan Menjadi Strategi Profit Berbasis Cerita Data & Validasi Statistik
- **Mahasiswa:** Arfi Adi Nugroho (`3324600019`) — 3 STr Sains Data Terapan A, PENS
- **Mata Kuliah:** Presentasi Data dan Storytelling (Dosen: Fitrah Maharani Humaira, S.Si., M.Kom.)
- **Format:** **Hybrid PPT + Live Demo Dashboard Streamlit**
- **Target Durasi:** **8 menit 30 detik** (aman di bawah batas maksimal **10 menit**)

---

## Checklist Persiapan Sebelum Rekam
1. Buka dek **Canva 12 Slide** (`https://canva.link/p1fwe3p4z3vxfmk`) atau file `.pptx` hasil ekspor dalam mode *Slide Show* / *Present* (resolusi 1920×1080, zoom 100%).
2. Di jendela browser terpisah, buka dashboard Streamlit (`http://localhost:8501` atau URL Streamlit Community Cloud v3), pastikan berada di tab **Ringkasan Eksekutif**, mode awal **Mode Gelap**, dan radio fokus pada **Fokus Mesin Profit (C1 & C2)**.
3. Siapkan OBS Studio / perekam layar dengan *audio input* jernih dan tampilkan wajah (opsional, pojok kanan bawah agar tidak menutupi visual).

---

## Timeline & Storyboard Ringkas

| Waktu | Media | Bagian Cerita | Fokus Penilaian |
| :---: | :--- | :--- | :--- |
| `00:00 – 00:45` | **Slide 1–2** | Pembukaan & *The Big Idea* (Awal Cerita) | Sub-CPMK.5 (Konteks & Hook) |
| `00:45 – 02:15` | **Slide 3–5** | Data (`N = 2.213`), 4 Persona & Evaluasi Penugasan 2 → UAS | Sub-CPMK.4 (4 Prinsip Desain) |
| `02:15 – 03:55` | **Slide 6–8** | Bukti Inferensia (`ε²`, `Recency`, Post-Hoc/Chi-Square, Paradoks Spearman) | Sub-CPMK.5 (Analisis Inferensia) |
| `03:55 – 07:45` | **Slide 9 → Browser Live** | **Live Demo 4 Tab Dashboard** (Toggle Tema, 4 KPI Hybrid, Heatmap & Produk, Playbook, Pemetaan Segmen) | Sub-CPMK.4 & Sub-CPMK.5 |
| `07:45 – 08:30` | **Slide 10–12** | 3 Pilar Aksi, Matriks Prioritas & Penutup | Sub-CPMK.5 (Akhir Cerita) |

---

## Naskah Lisan Lengkap

### [00:00 – 00:45] Pembukaan & Awal Cerita (Slide 1 → Slide 2)
> *(Tampilkan Slide 1)*
> "Assalamualaikum warahmatullahi wabarakatuh. Selamat pagi Bu Fitrah dan teman-teman semua. Saya Arfi Adi Nugroho, NRP `3324600019`, dari kelas 3 STr Sains Data Terapan A. Hari ini saya akan mempresentasikan penyempurnaan dashboard segmentasi pelanggan untuk UAS Presentasi Data dan Storytelling."
>
> *(Pindah ke Slide 2)*
> "Mari mulai dari paradoks bisnis yang paling krusial di dataset ini. Dari total **2.213 pelanggan valid**, hanya **32,4% pelanggan** — yakni **Cluster 1 (*Traditional Affluents*)** dan **Cluster 2 (*Absolute Sultans*)** — yang menyumbang **68,3% total pendapatan**, senilai hampir **\$917 ribu**. Sebaliknya, segmen terbesar kita, **Cluster 0 (*Budget-Conscious Browsers*)**, mencakup **45,9% populasi** tetapi hanya menghasilkan **7,6% pendapatan**. Artinya, strategi promosi satu-untuk-semua berisiko memboroskan anggaran di segmen berdaya beli rendah sekaligus menggerus margin segmen paling menguntungkan."

---

### [00:45 – 02:15] Data, 4 Persona & Evaluasi Penugasan 2 → UAS (Slide 3 → Slide 5)
> *(Pindah ke Slide 3 & 4)*
> "Secara metodologi, data mentah berisi `2.240` baris. Setelah menghapus `24` data kosong dan `3` outlier ekstrem — termasuk satu pelanggan berpendapatan tidak wajar `\$666.666` dan usia di atas 110 tahun — tersisa **`2.213` pelanggan valid**. Menggunakan `RobustScaler`, reduksi dimensi `PCA` pada 21 fitur, dan `K-Means` dengan `K = 4`, model memperoleh *Silhouette Score* `0,5012` dan *Davies-Bouldin Index* `0,7714`, menghasilkan empat segmen dengan posisi nilai vs frekuensi seperti pada Slide 4."
>
> *(Pindah ke Slide 5)*
> "Pada Penugasan 2 sebelumnya, saya telah menerapkan *Storytelling with Data* Bab 1 dan 2 — mengganti *Treemap*, *Bubble*, dan *Snake Plot*. Namun saat diaudit ulang menggunakan 4 prinsip desain **Sub-CPMK.4**, ditemukan sejumlah celah kritis yang kini saya perbaiki untuk UAS:
> 1. **Acceptance (Kredibilitas):** Banner Penugasan 2 keliru menulis bahwa C1 dan C2 menguasai `>80%` pendapatan, padahal angka aktualnya **`68,27%`**. Selain itu, `data_loader.py` sebelumnya belum menyaring 3 outlier ekstrem sehingga grafik *Income Boxplot* tertekan ke bawah. Keduanya kini diperbaiki dan disertai 4 KPI Hybrid.
> 2. **Affordances:** Saya menambahkan *strategic color highlighting* agar mata langsung tertuju ke segmen profit, mengganti seluruh judul grafik menjadi *action title*, serta menghilangkan gridlines dan sumbu angka yang redundan.
> 3. **Accessibility:** Kontras teks abu-abu lama terlalu rendah untuk standar WCAG AA, nama fitur masih memakai nama kolom Python seperti `MntWines`, dan histogram usia memakai frekuensi absolut. Kini seluruh label diterjemahkan ke Bahasa Indonesia, histogram usia memakai proporsi persentase, palet warna dibuat *colorblind-safe*, dan tersedia **Dual-Theme Toggle** Mode Gelap serta Mode Terang.
> 4. **Aesthetics:** Tinggi grafik per baris diseragamkan dan struktur dirampingkan menjadi 4 tab proporsional tanpa awalan angka agar bebas tumpang-tindih."

---

### [02:15 – 03:55] Bukti Analisis Inferensia (Slide 6 → Slide 8)
> *(Pindah ke Slide 6)*
> "Untuk memastikan keempat segmen ini bukan sekadar kebetulan pengelompokan, saya melakukan uji **analisis inferensia**. Karena seluruh 14 fitur numerik tidak berdistribusi normal (Shapiro-Wilk *p* < 0,001) dan 13 di antaranya tidak homogen (Levene *p* < 0,05), pengujian menggunakan uji non-parametrik **Kruskal-Wallis** dan *effect size* **Epsilon-squared ($\varepsilon^2$)**.
> Hasilnya, `Total_Spent` ($\varepsilon^2 = 0{,}788$) dan `Total_Purchases` ($\varepsilon^2 = 0{,}729$) — yang keduanya merupakan variabel validasi eksternal di luar input PCA — membedakan keempat klaster secara sangat kuat. Namun lihat batang berwarna oranye di paling bawah: **`Recency` atau jeda belanja terakhir tidak berbeda signifikan (*H* = `0,32`, *p* = `0,956`)**! Rata-rata jeda belanja semua segmen sama-sama di kisaran 49 hari. Ini insight bisnis yang sangat penting: **pelanggan VIP C1 dan C2 sama rentannya untuk menjadi pasif (*dormant*) seperti pelanggan lainnya**."
>
> *(Pindah ke Slide 7 & 8)*
> "Selanjutnya pada Slide 7, uji lanjutan Mann-Whitney U (Holm-Bonferroni) membuktikan seluruh 6 pasangan klaster berbeda pada `Total_Spent` dan `Income`, sementara Chi-Square menunjukkan jumlah tanggungan anak berasosiasi kuat (*Cramér's V* = `0,348`, *p* < 0,001). Pada Slide 8, korelasi rank Spearman mengungkap paradoks perilaku: tingginya kunjungan website justru berasosiasi negatif dengan total belanja ($\rho = -0{,}476$, *p* < 0,001) karena didominasi *window-shopping* di C0, sedangkan intensitas transaksi diskon tidak berasosiasi signifikan ($\rho = -0{,}015$, *p* = `0,477`). Seluruh temuan ini menyatakan **asosiasi statistik, bukan hubungan sebab-akibat**."

---

### [03:55 – 07:45] LIVE DEMO DASHBOARD STREAMLIT (Slide 9 → Browser)
> *(Tampilkan Slide 9 sekilas sebagai jembatan, lalu alihkan tampilan ke Browser Streamlit)*
> "Setelah melihat bukti statistik pada Slide 6 hingga 8, mari kita lihat implementasi langsungnya pada dashboard bisnis 4 tab (`Ringkasan Eksekutif`, `Profil Segmen`, `Rekomendasi Strategis`, dan `Pemetaan Segmen`) yang sengaja dirancang ringkas, bebas clutter akademis, dan fokus pada pengambilan keputusan."

- **`[04:05 – 05:00]` Tab Ringkasan Eksekutif (Makro & KPI):**
  > "Di bagian atas kanan tersedia **Dual-Theme Toggle**. Saat saya klik **Mode Terang**, seluruh permukaan aplikasi, kapsul KPI, tab, dan sumbu grafik Plotly langsung menyesuaikan dengan kontras WCAG AA yang bersih; lalu kita kembalikan ke **Mode Gelap**."
  > *(Klik Mode Terang sebentar, tunggu 2 detik, lalu kembalikan ke Mode Gelap)*
  > "Di bawahnya ada **4 KPI Hybrid**: Total Pendapatan `\$1.34M` dengan `68,3%` berasal dari C1 & C2, `2.213` pelanggan valid, indikator risiko dini `55,6%` VIP pasif lebih dari 45 hari, dan *counter-metric* Rasio Diskon VIP hanya `8,3%`. Di bawahnya tersedia kontrol **Sorot Fokus Segmen** yang mengendalikan ketiga grafik makro — populasi, revenue, dan Value vs Engagement — secara serentak."

- **`[05:00 – 06:05]` Tab Profil Segmen (Perilaku, Produk & Demografi):**
  > *(Klik tab Profil Segmen)*
  > "Masuk ke tab Profil Segmen untuk membedah karakter tiap segmen. Di bagian atas ada **Heatmap Makro** berlabel Bahasa Indonesia dan grafik **Komposisi Kategori Produk** yang menyorot dominasi *Wine* dan *Daging* (70%–85%) di semua klaster. Jika kita pilih **Cluster 2: Absolute Sultans**, seluruh grafik detail di bawah otomatis menyesuaikan — lihat histogram usia berbasis persentase dengan garis median, serta *Income Boxplot* di paling bawah yang kini tampil proporsional karena anomali `\$666.666` sudah dibersihkan."

- **`[06:05 – 06:50]` Tab Rekomendasi Strategis (Prioritas & Playbook):**
  > *(Klik tab Rekomendasi Strategis)*
  > "Masuk ke tab Rekomendasi Strategis untuk peta aksi bisnis. Di sini tersaji **Matriks Prioritas Alokasi Fokus** lengkap dengan kanal utama dan KPI target per segmen, diikuti *playbook* pemasaran, retensi — termasuk pemicu *re-engagement* saat `Recency` VIP melewati 45 hari — serta pendekatan omnichannel."

- **`[06:50 – 07:45]` Tab Pemetaan Segmen (Implementasi Operasional):**
  > *(Klik tab Pemetaan Segmen)*
  > "Terakhir, agar model klastering dapat langsung dipakai tim operasional, tersedia fitur **Pemetaan Segmen**. Dengan tombol **Muat Profil Contoh**, saya cukup klik satu kali — misalnya **Profil C2: Sultan** — lalu tekan **Petakan Segmen Pelanggan**. Pipeline `RobustScaler → PCA → KMeans` langsung memetakan pelanggan tersebut berdasarkan *centroid* terdekat ke **Cluster 2: Absolute Sultans**, menandai posisinya dengan ikon bintang di atas sebaran populasi, dan menampilkan tindakan prioritas pemasarannya."

---

### [07:45 – 08:30] Penutup & Kesimpulan (Slide 10 → Slide 12)
> *(Kembali ke Slide 10, 11, dan 12 di Canva/PPT)*
> "Sebagai penutup pada Slide 10 dan 11, inti cerita data kita jelas: jangan habiskan anggaran untuk membakar diskon bagi semua orang. Fokuskan layanan premium dan pencegahan pasif pada **32,4% segmen atas (C1 & C2)** yang menggerakkan **68,3% pendapatan**, gunakan promo terarah untuk volume di **C3**, dan otomatisasi berbiaya rendah untuk **C0**."
>
> *(Pindah ke Slide 12)*
> "Seluruh kode, skrip uji inferensia, tautan tiga versi evolusi dashboard Streamlit, dan dokumentasi telah saya lampirkan pada Laporan UAS. Terima kasih atas perhatiannya, wassalamualaikum warahmatullahi wabarakatuh."
