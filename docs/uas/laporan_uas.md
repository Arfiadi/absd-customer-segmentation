# LAPORAN UJIAN AKHIR SEMESTER (UAS)
## Presentasi Data dan Storytelling — Evaluasi Visualisasi Dashboard, Validasi Statistik Inferensia, dan Cerita Data Segmentasi Pelanggan

- **Nama Mahasiswa:** Arfi Adi Nugroho
- **NRP:** `3324600019`
- **Kelas:** 3 STr Sains Data Terapan A
- **Dosen Pengampu:** Fitrah Maharani Humaira, S.Si., M.Kom.
- **Institusi:** Program Studi Sains Data Terapan, Departemen Teknik Informatika dan Komputer, Politeknik Elektronika Negeri Surabaya (PENS)
- **Tahun Akademik:** 2026/2027

---

## RINGKASAN EKSEKUTIF

Alokasi anggaran pemasaran secara seragam pada seluruh basis pelanggan ritel mengakibatkan inefisiensi biaya akuisisi pada segmen berdaya beli rendah sekaligus melemahkan retensi pelanggan bernilai transaksi tinggi. Penelitian terapan ini mengevaluasi dan merancang ulang aplikasi visualisasi segmentasi pelanggan (*K-Means Clustering* dengan `K = 4` berbasis 21 fitur perilaku dan demografi) agar memenuhi empat prinsip perancangan visual—*affordances, accessibility, aesthetics,* dan *acceptance*—serta memvalidasi perbedaan antarklaster melalui pengujian inferensia non-parametrik pada `N = 2.213` pelanggan valid. Hasil analisis menunjukkan bahwa `32,4%` pelanggan pada Cluster 1 dan Cluster 2 menghasilkan `68,3%` total pendapatan historis (`\$917.114` dari `\$1.343.342`), namun variabel jeda belanja terakhir (*Recency*) tidak berbeda signifikan secara statistik antarklaster (Kruskal-Wallis $H = 0{,}32; p = 0{,}956$), dengan `55,6%` pelanggan bernilai tinggi memiliki jeda transaksi lebih dari 45 hari. Temuan tersebut mendasari pergeseran strategi promosi dari pemberian diskon umum menjadi program retensi proaktif berbasis batas waktu jeda bagi segmen bernilai tinggi serta pengendalian biaya akuisisi pada segmen penelusur web berbelanja rendah.

---

## BAB I — PENDAHULUAN

### 1.1 Latar Belakang
Perusahaan ritel berbasis saluran omnichannel sering menghadapi ketidaksesuaian antara alokasi anggaran promosi dan kontribusi pendapatan nyata tiap kelompok pelanggan. Pemberian potongan harga yang sama kepada seluruh basis pelanggan berpotensi mendorong pengeluaran pemasaran pada segmen yang hanya menelusuri katalog tanpa konversi belanja memadai, sembari mengurangi margin keuntungan dari pelanggan yang bersedia berbelanja pada harga normal.

Pada Penugasan 2 sebelumnya, prototipe aplikasi dashboard segmentasi pelanggan telah diperbaiki menggunakan konsep dasar *Storytelling with Data (SWD)* Bab 1 dan Bab 2, yakni dengan mengganti grafik Treemap, Bubble Chart, dan Snake Plot menjadi Horizontal Bar Chart, Scatter Plot dua dimensi, serta Heatmap. Namun, audit lanjutan untuk Ujian Akhir Semester (UAS) mengungkap tiga celah mendasar: narasi utama sebelumnya keliru menyatakan bahwa klaster atas menguasai lebih dari `80%` pendapatan padahal angka aktualnya adalah `68,27%`, pemuat data aplikasi belum menyingkirkan tiga data pencilan ekstrem (*outlier*) yang sudah dibuang pada *notebook* pelatihan model, serta belum tersedia bukti uji inferensia untuk memverifikasi apakah perbedaan karakteristik antarsegmen bermakna secara statistik.

### 1.2 Konteks Audiens dan Gagasan Utama
Penyusunan laporan dan penyempurnaan dashboard mengacu pada kerangka konteks komunikasi data *Who, What,* dan *How*. Audiens utama (*Who*) adalah manajer pemasaran, tim pengelolaan retensi pelanggan (CRM), serta pengambil keputusan bisnis tingkat eksekutif. Tindakan yang diharapkan (*What*) mencakup pengalihan subsidi promosi massal menjadi program retensi eksklusif serta pemicu interaksi ulang sebelum pelanggan bernilai tinggi menjadi pasif (*dormant*). Bukti pendukung (*How*) disusun secara kronologis mengikuti alur cerita data Awal, Tengah, dan Akhir melalui integrasi model K-Means, uji statistik non-parametrik, serta dashboard interaktif empat tab.

> **Gagasan Utama (*The Big Idea*):** Hanya **32,4% pelanggan** (Cluster 1 *Traditional Affluents* dan Cluster 2 *Absolute Sultans*) yang menyumbang **68,3% total pendapatan historis (\$917.114)**, sedangkan segmen terbesar Cluster 0 *Budget-Conscious Browsers* (**45,9% populasi**) hanya menghasilkan **7,6% pendapatan (\$102.581)**; karena risiko pelanggan menjadi pasif tersebar merata di seluruh segmen, subsidi diskon massal harus dialihkan menjadi perlindungan margin dan pemantauan jeda belanja segmen bernilai tinggi.

### 1.3 Tujuan dan Ruang Lingkup
Laporan ini bertujuan mendokumentasikan secara terpadu: (1) audit kualitas data dan pemodelan segmentasi pelanggan pada populasi valid; (2) hasil analisis statistik inferensia beserta batasan metodologisnya; (3) evaluasi kritis dashboard Penugasan 2 berdasarkan prinsip *affordances, accessibility, aesthetics,* dan *acceptance* beserta implementasi perbaikannya; serta (4) rumusan rekomendasi strategis operasional dan kelengkapan luaran presentasi.

---

## BAB II — DATA DAN METODOLOGI

### 2.1 Sumber Data dan Tahapan Pembersihan
Data penelitian bersumber dari catatan kampanye pemasaran pelanggan ritel (`marketing_campaign.csv`) yang awalnya terdiri atas `2.240` baris observasi dan `29` atribut demografis, pengeluaran produk, kanal transaksi, serta respons kampanye promosi. Tahap prapemrosesan menyelaraskan logika pembersihan pada aplikasi dashboard dengan sel pelatihan model pada *notebook* agar seluruh metrik bisnis maupun inferensia dihitung pada himpunan data yang identik.

Pertama, sebanyak `24` baris dengan nilai pendapatan tahunan (`Income`) kosong dihapus sehingga tersisa `2.216` observasi. Kedua, diterapkan penyaringan anomali ekstrem berupa dua observasi tahun lahir tidak wajar (`ID 11004` dengan tahun lahir `1893` atau usia 121 tahun dan `ID 1150` dengan tahun lahir `1899` atau usia 115 tahun) serta satu observasi pendapatan ekstrem (`ID 9432` dengan pendapatan `\$666.666` tetapi total pengeluaran historis hanya `\$62`). Setelah ketiga pencilan tersebut disingkirkan melalui syarat `Year_Birth >= 1900` dan `Income < 600.000`, diperoleh populasi analisis valid sebanyak **`N = 2.213` pelanggan** dengan total akumulasi belanja **`\$1.343.342`**.

### 2.2 Arsitektur Segmentasi Pelanggan
Proses segmentasi menggunakan model juara Skenario B yang memadukan `21` fitur perilaku belanja (enam kategori produk: Wine, Daging, Buah, Ikan, Kudapan, dan Produk Gold), frekuensi transaksi pada tiga kanal (toko fisik, situs web, dan katalog), jumlah kunjungan web per bulan, transaksi diskon, total promosi yang diterima (`Total_Promos`), riwayat keluhan, lama bergabung, serta profil demografi. Seluruh fitur distandardisasi menggunakan `RobustScaler` guna meredam pengaruh kemencengan distribusi, direduksi dimensinya melalui *Principal Component Analysis (PCA)* menjadi dua komponen utama, lalu dikelompokkan dengan algoritma K-Means pada `K = 4`.

Berdasarkan evaluasi internal klastering pada Skenario B, model mencapai *Silhouette Score* sebesar `0,5012` dan *Davies-Bouldin Index* sebesar `0,7714`. Profil deskriptif keempat segmen yang dihasilkan disajikan pada Tabel 1, sedangkan perbandingan proporsi populasi terhadap kontribusi pendapatan digambarkan pada Gambar 1.

**Tabel 1.** Ringkasan Profil Empat Segmen Pelanggan pada Populasi Valid (`N = 2.213`)

| Segmen Pelanggan | Populasi (%) | Total Belanja (%) | Rata-rata Belanja | Median Belanja | Median Pendapatan | Rata-rata Transaksi |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| C0: Budget-Conscious Browsers | `1.016` (`45,91%`) | `\$102.581` (`7,64%`) | `\$101,0` | `\$63,5` | `\$34.733` | `6,0x` |
| C1: Traditional Affluents | `477` (`21,55%`) | `\$551.180` (`41,03%`) | `\$1.155,5` | `\$1.105,0` | `\$71.488` | `19,4x` |
| C2: Absolute Sultans | `240` (`10,85%`) | `\$365.934` (`27,24%`) | `\$1.524,7` | `\$1.495,0` | `\$77.475` | `19,8x` |
| C3: Smart Veterans | `480` (`21,69%`) | `\$323.647` (`24,09%`) | `\$674,3` | `\$590,5` | `\$55.604` | `16,2x` |

![Gambar 1. Perbandingan porsi populasi terhadap kontribusi pendapatan tiap segmen pada N = 2.213 pelanggan valid.](figures/fig1_populasi_vs_revenue.png)

### 2.3 Rancangan Analisis Statistik Inferensia
Pengujian inferensia dirancang dalam tiga tahap berurutan menggunakan pustaka SciPy pada tingkat signifikansi $\alpha = 0{,}05$. Tahap pertama adalah uji prasyarat parametrik pada 14 fitur numerik melalui uji normalitas Shapiro-Wilk per klaster dan uji homogenitas varians Levene. Apabila salah satu asumsi dilanggar, pengujian beralih ke uji non-parametrik Kruskal-Wallis $H$ disertai ukuran efek *Epsilon-squared* ($\varepsilon^2$) dan uji lanjut berpasangan Mann-Whitney U dengan koreksi Holm-Bonferroni untuk mengendalikan galat tipe I.

Tahap kedua menguji asosiasi empat fitur kategorik terhadap keanggotaan klaster menggunakan *Chi-Square Test of Independence* dan ukuran asosiasi Cramér's $V$. Khusus fitur dengan sel frekuensi harapan kurang dari 5, nilai $p$ diverifikasi ulang menggunakan simulasi Monte Carlo sebanyak 10.000 iterasi dengan seed tetap agar deterministik. Tahap ketiga mengevaluasi arah dan kekuatan hubungan monoton antarvariabel kunci menggunakan korelasi peringkat Spearman. Untuk menjaga objektivitas evaluasi terhadap isu *post-selection inference* akibat label klaster yang diturunkan dari 21 fitur PCA, variabel turunan di luar input PCA (`Total_Spent`, `Total_Purchases`, dan `Total_Children`) dipisahkan sebagai tolok ukur validasi eksternal.

---

## BAB III — HASIL ANALISIS INFERENSIA DAN PEMBAHASAN

### 3.1 Hasil Uji Prasyarat Normalitas dan Homogenitas Varians
Pengujian Shapiro-Wilk pada masing-masing klaster menunjukkan bahwa seluruh 14 fitur numerik menyimpang jauh dari distribusi normal (seluruh nilai $p_{\min} < 10^{-12}$). Sejalan dengan itu, uji Levene membuktikan bahwa 13 dari 14 fitur bersifat heteroskedastik ($p < 0{,}05$), antara lain `Total_Spent` ($F = 339{,}42; p < 0{,}001$) dan `Income` ($F = 7{,}12; p < 0{,}001$). Hanya variabel `Recency` yang memiliki varians homogen di keempat segmen ($F = 0{,}30; p = 0{,}824$). Pelanggaran asumsi normalitas dan homogenitas tersebut memberikan dasar metodologis yang kuat untuk memakai pendekatan non-parametrik Kruskal-Wallis serta penyajian statistik deskriptif berbasis median.

### 3.2 Uji Kruskal-Wallis dan Uji Lanjut Post-Hoc
Tabel 2 merangkum hasil uji Kruskal-Wallis $H$ yang diurutkan menurut besar ukuran efek *Epsilon-squared*, sedangkan visualisasi perbandingan peringkat kekuatan pembedanya ditampilkan pada Gambar 2. Dua variabel validasi eksternal di luar pembentuk PCA—yakni `Total_Spent` ($H = 1.744{,}48; p < 0{,}001; \varepsilon^2 = 0{,}788$) dan `Total_Purchases` ($H = 1.612{,}62; p < 0{,}001; \varepsilon^2 = 0{,}729$)—mencapai kategori efek sangat besar. Besarnya pemisahan pada indikator luar model tersebut menegaskan bahwa pengelompokan K-Means tidak sekadar mereplikasi skala matematis PCA, melainkan benar-benar memisahkan kapasitas belanja serta keaktifan transaksi pelanggan.

**Tabel 2.** Hasil Uji Kruskal-Wallis $H$ dan Ukuran Efek Epsilon-Squared pada 14 Fitur Numerik (`N = 2.213`)

| Fitur Numerik | Peran Validasi | Kruskal-Wallis $H$ | $p$-value | Ukuran Efek ($\varepsilon^2$) | Kategori Efek |
| :--- | :--- | :---: | :---: | :---: | :--- |
| Total Pengeluaran ($) | Eksternal | `1.744,48` | `< 0,001` | `0,788` | Sangat Besar |
| Belanja Daging ($) | Input PCA | `1.678,57` | `< 0,001` | `0,759` | Sangat Besar |
| Total Transaksi | Eksternal | `1.612,62` | `< 0,001` | `0,729` | Sangat Besar |
| Transaksi Katalog | Input PCA | `1.567,24` | `< 0,001` | `0,708` | Sangat Besar |
| Belanja Wine ($) | Input PCA | `1.493,66` | `< 0,001` | `0,675` | Sangat Besar |
| Pendapatan Tahunan ($) | Input PCA | `1.447,84` | `< 0,001` | `0,654` | Sangat Besar |
| Transaksi Toko Fisik | Input PCA | `1.329,61` | `< 0,001` | `0,601` | Sangat Besar |
| Transaksi Website | Input PCA | `1.201,52` | `< 0,001` | `0,543` | Sangat Besar |
| Kunjungan Web / Bulan | Input PCA | `769,06` | `< 0,001` | `0,347` | Besar |
| Transaksi Diskon/Deals | Input PCA | `671,35` | `< 0,001` | `0,303` | Besar |
| Total Promo Diterima | Input PCA | `235,29` | `< 0,001` | `0,105` | Sedang |
| Usia (Tahun) | Input PCA | `109,63` | `< 0,001` | `0,048` | Kecil |
| Lama Bergabung (Hari) | Input PCA | `98,03` | `< 0,001` | `0,043` | Kecil |
| **Jeda Belanja Terakhir (Hari)** | **Input PCA** | **`0,32`** | **`0,956`** | **`0,000`** | **Tidak Signifikan** |

![Gambar 2. Peringkat ukuran efek Epsilon-squared antar-segmen yang memperlihatkan posisi non-signifikan pada variabel Recency.](figures/fig3_effect_size_kruskal.png)

Temuan paling bernilai strategis terletak pada baris terbawah Tabel 2: variabel jeda belanja terakhir (`Recency`) menjadi satu-satunya fitur numerik yang tidak berbeda signifikan antarklaster ($H = 0{,}32; p = 0{,}956; \varepsilon^2 = 0{,}000$). Rata-rata jeda belanja terakhir di keempat klaster seragam di rentang `48,5` hingga `49,5` hari (`C0: 49,1` hari; `C1: 49,5` hari; `C2: 48,9` hari; `C3: 48,5` hari), dan uji lanjut Post-Hoc Mann-Whitney U menunjukkan 0 dari 6 pasangan klaster yang signifikan (seluruh $p_{\text{adj}} = 1{,}000$). Secara praktis, temuan ini mengindikasikan bahwa pelanggan bernilai tertinggi pada C1 dan C2 tidak kebal terhadap risiko berhenti bertransaksi; proporsi pelanggan C1 dan C2 yang telah melampaui jeda belanja 45 hari mencapai `55,6%` (`399` dari `717` pelanggan).

Pada uji lanjut Mann-Whitney U berpasangan dengan koreksi Holm-Bonferroni, variabel `Total_Spent` dan `Income` menunjukkan perbedaan signifikan pada seluruh enam pasangan klaster ($p_{\text{adj}} < 0{,}001$). Sebaliknya, pada `Total_Purchases`, pasangan `C1 vs C2` tidak berbeda secara statistik ($p_{\text{adj}} = 0{,}212$ dengan median transaksi 19 kali vs 20 kali). Fakta ini menjelaskan bahwa kedua segmen teratas tersebut sama-sama aktif berbelanja, tetapi C2 mampu membelanjakan nilai keranjang yang jauh lebih tinggi per kunjungan (median belanja total `\$1.495` vs `\$1.105`). Sementara itu, pada kunjungan situs web per bulan (`NumWebVisitsMonth`), pasangan `C0 vs C3` tidak berbeda signifikan ($p_{\text{adj}} = 0{,}513$; median sama-sama 7 kali per bulan), padahal konversi total belanja C3 hampir sepuluh kali lipat lebih tinggi dibanding C0 (median `\$590,5` vs `\$63,5`).

### 3.3 Uji Asosiasi Kategorik dan Korelasi Peringkat Spearman
Pengujian asosiasi fitur kategorik terhadap segmen pelanggan disajikan pada Tabel 3. Jumlah tanggungan anak di rumah tangga (`Total_Children`), yang juga merupakan fitur eksternal di luar PCA, menunjukkan asosiasi kuat ($\chi^2 = 802{,}49; df = 9; p < 0{,}001;$ Cramér's $V = 0{,}348$). Tingkat pendidikan memiliki asosiasi lemah hingga sedang ($\chi^2 = 136{,}98; df = 12; p < 0{,}001; V = 0{,}144$), sedangkan status pasangan hidup bersama tidak menunjukkan asosiasi bermakna ($p = 0{,}519; V = 0{,}032$). Pada riwayat keluhan pelanggan (`Complain`), ditemukan sel dengan frekuensi harapan minimal `2,28` (< 5), sehingga dilakukan verifikasi simulasi Monte Carlo 10.000 iterasi yang mengonfirmasi tidak adanya asosiasi signifikan ($p_{\text{MC}} = 0{,}388; V = 0{,}043$).

**Tabel 3.** Hasil Uji Asosiasi Chi-Square dan Cramér's V pada Empat Variabel Kategorik (`N = 2.213`)

| Variabel Kategorik | Peran | Chi-Square ($df$) | $p$-value Efektif | Cramér's $V$ | Catatan Asumsi | Kesimpulan |
| :--- | :--- | :---: | :---: | :---: | :--- | :--- |
| Total Tanggungan Anak | Eksternal | `802,49 (df=9)` | `< 0,001` | `0,348` | Asumsi frekuensi harapan >= 5 terpenuhi | Signifikan |
| Tingkat Pendidikan | Input PCA | `136,98 (df=12)` | `< 0,001` | `0,144` | Asumsi frekuensi harapan >= 5 terpenuhi | Signifikan |
| Riwayat Komplain | Input PCA | `4,07 (df=3)` | `0,388` | `0,043` | Min expected < 5; diverifikasi Monte Carlo (10.000 simulasi) | Tidak Signifikan |
| Status Pasangan | Input PCA | `2,26 (df=3)` | `0,519` | `0,032` | Asumsi frekuensi harapan >= 5 terpenuhi | Tidak Signifikan |

Analisis korelasi peringkat Spearman pada Tabel 4 dan Gambar 3 mengungkap dua paradoks perilaku yang berlawanan dengan asumsi pemasaran konvensional. Pertama, meskipun frekuensi transaksi ($\rho = 0{,}910; p < 0{,}001$) dan pendapatan tahunan ($\rho = 0{,}853; p < 0{,}001$) berasosiasi positif sangat kuat dengan total pengeluaran, frekuensi kunjungan situs web per bulan justru berasosiasi negatif signifikan terhadap total belanja ($\rho = -0{,}476; p < 0{,}001$). Pola negatif tersebut dipicu oleh perilaku *window-shopping* pada segmen C0 yang sering membuka situs web tetapi jarang menyelesaikan transaksi bernilai besar. Kedua, jumlah transaksi menggunakan kupon diskon (`NumDealsPurchases`) tidak berasosiasi signifikan dengan peningkatan total pengeluaran pelanggan ($\rho = -0{,}015; p = 0{,}477$), serta proporsi transaksi diskon pada segmen VIP hanya `8,3%` berbanding jauh di bawah C3 sebesar `26,9%`.

**Tabel 4.** Ringkasan Korelasi Peringkat Spearman terhadap Total Pengeluaran Pelanggan (`N = 2.213`)

| Pasangan Variabel | Koefisien Spearman ($\rho$) | $p$-value | Status |
| :--- | :---: | :---: | :--- |
| Frekuensi Transaksi vs Total Pengeluaran | `0,910` | `< 0,001` | Signifikan |
| Pendapatan Tahunan vs Total Pengeluaran | `0,853` | `< 0,001` | Signifikan |
| Jumlah Tanggungan Anak vs Total Pengeluaran | `-0,484` | `< 0,001` | Signifikan |
| Kunjungan Web/Bulan vs Total Pengeluaran | `-0,476` | `< 0,001` | Signifikan |
| Transaksi Diskon/Deals vs Total Pengeluaran | `-0,015` | `0,477` | Tidak Signifikan |

![Gambar 3. Hubungan negatif frekuensi kunjungan web terhadap total pengeluaran serta ketiadaan korelasi pada transaksi diskon.](figures/fig5_spearman_paradox.png)

### 3.4 Keterbatasan Metodologis
Seluruh temuan uji Kruskal-Wallis, Mann-Whitney U, Chi-Square, dan korelasi Spearman dalam penelitian ini mengindikasikan asosiasi statistik serta tingkat separabilitas antarsegmen, bukan hubungan sebab-akibat. Penetapan efektivitas kausal dari rekomendasi promosi—seperti pemberian insentif retensi atau pengurangan iklan berbayar—tetap memerlukan pengujian lapangan terkontrol seperti *A/B testing* sebelum diterapkan menyeluruh. Selain itu, pengujian inferensia terhadap variabel yang ikut membentuk ruang PCA mengandung risiko sirkularitas (*post-selection inference*), sehingga validitas segmentasi paling objektif bertumpu pada ketiga variabel eksternal di luar input PCA.

---

## BAB IV — EVALUASI DAN HASIL PENGEMBANGAN DASHBOARD

### 4.1 Evaluasi Dashboard Penugasan 2 Berdasarkan Empat Prinsip Desain
Audit kritis terhadap dashboard Penugasan 2 (v2) dilakukan menggunakan empat prinsip desain antarmuka data analitik, yaitu *affordances, accessibility, aesthetics,* dan *acceptance*. Pada versi terdahulu, seluruh klaster ditampilkan dengan warna setara sehingga perhatian audiens tidak diarahkan ke penggerak pendapatan utama, judul grafik masih menyebut tipe visualisasi, sejumlah tabel masih memunculkan nama kolom mentah Python seperti `MntWines` dan `Kidhome`, serta histogram usia memakai frekuensi absolut sehingga kurva C2 (240 pelanggan) tampak tenggelam terhadap populasi besar C0 (1.016 pelanggan).

Pada aspek keandalan dan akurasi (*acceptance*), ditemukan kesalahan substansial berupa klaim teks statis bahwa segmen C1 dan C2 menghasilkan lebih dari `80%` pendapatan, padahal perhitungan aktual membuktikan porsinya sebesar `68,27%`. Di samping itu, tiga data pencilan ekstrem masih lolos ke dalam dashboard v2 sehingga grafik distribusi pendapatan (*boxplot*) tertekan ke bawah akibat anomali `\$666.666`. Rangkuman perbaikan dari versi Penugasan 2 (*Before*) menuju versi akhir UAS (*After*) disusun pada Tabel 5.

**Tabel 5.** Perbandingan Evaluasi Dashboard Penugasan 2 (*Before*) dan Penyempurnaan UAS (*After*)

| Prinsip Desain | Kondisi Dashboard Penugasan 2 (*Before*) | Perbaikan pada Dashboard UAS v3 (*After*) |
| :--- | :--- | :--- |
| **Affordances** | Warna merata tanpa penekanan; judul menyebut nama tipe grafik; garis kisi dan sumbu angka redundan; boxplot pendapatan tidak menyorot klaster terpilih. | Penerapan *strategic color highlighting* (aksen fokus C1 & C2 vs slate redup); kontrol sorot fokus segmen; seluruh judul diubah menjadi judul aksi; garis kisi redundan dibersihkan. |
| **Accessibility** | Kontras teks abu-abu `#888` di bawah rasio WCAG AA (~4,2:1); nama fitur teknis mentah; histogram usia memakai frekuensi absolut; campuran istilah Inggris-Indonesia. | Tombol alih tema Mode Gelap dan Mode Terang berstandar kontras $\ge$ WCAG AA serta palet *colorblind-safe*; terjemahan label Bahasa Indonesia; histogram usia berbasis persentase dengan garis median. |
| **Aesthetics** | Margin antar-grafik tidak seragam; kartu strategi memiliki tinggi tetap 260 px yang memotong teks; spanduk teks panjang dan isi antar-tab masih tumpang-tindih. | Penyeragaman tinggi serta margin per baris; heatmap 18 fitur dikelompokkan tematik; kartu tata letak responsif; penyederhanaan menjadi empat tab proporsional tanpa awalan angka. |
| **Acceptance** | Narasi statis keliru mengklaim `>80%` pendapatan (aktual `68,27%`); meloloskan 3 data pencilan ekstrem; KPI awal hanya deskriptif tanpa indikator risiko; input simulasi manual 21 kolom. | Perhitungan angka dinamis dari `N = 2.213`; penyelarasan filter *outlier* notebook; pembaruan 4 KPI Hibrida; pemisahan tabel inferensia ke laporan; penyediaan 4 profil contoh cepat pada pemetaan segmen. |

### 4.2 Arsitektur Dashboard Versi Akhir dan Hasil Visualisasi
Aplikasi dashboard UAS versi akhir (v3) disusun menjadi empat halaman tab utama berorientasi keputusan bisnis tanpa awalan angka—yakni **Ringkasan Eksekutif**, **Profil Segmen**, **Rekomendasi Strategis**, dan **Pemetaan Segmen**. Pengujian statistik inferensia yang bersifat akademis sengaja ditempatkan secara terpisah pada Bab III laporan dan materi presentasi agar antarmuka dashboard tetap bersih bagi pengguna bisnis dan terhindar dari pengulangan konten antartab.

Halaman **Ringkasan Eksekutif** menampilkan empat KPI Hibrida yang dirancang memadukan ukuran skala dan indikator aksi: Total Pendapatan (`\$1.34M` dengan kontribusi `68,3%` dari C1 dan C2), Pelanggan Valid (`2.213` dengan `32,4%` segmen bernilai tinggi), indikator peringatan dini (*leading indicator*) VIP Pasif dengan jeda lebih dari 45 hari (`55,6%` atau `399` pelanggan yang membutuhkan retensi), serta metrik pengimbang (*counter-metric*) Rasio Diskon VIP (`8,3%` berbanding jauh lebih rendah dari `26,9%` pada C3). Seluruh grafik pada halaman pertama tersebut—yakni batang populasi, batang kontribusi pendapatan, dan sebaran nilai terhadap frekuensi transaksi (Gambar 4)—terhubung secara interaktif dengan kontrol sorot segmen.

Halaman **Profil Segmen** mengintegrasikan perbandingan makro lintas klaster (heatmap 18 fitur berlabel Bahasa Indonesia dan komposisi persentase enam kategori produk yang didominasi Wine serta Daging sebesar `69,5%` hingga `85,0%`) dengan analisis terperinci tiap klaster termasuk distribusi pendapatan bersih bebas pencilan `\$666.666` (Gambar 5). Halaman **Rekomendasi Strategis** merangkum matriks prioritas alokasi anggaran dan panduan operasional per segmen, sedangkan halaman **Pemetaan Segmen** memampukan tim pemasaran memetakan profil pelanggan baru ke klaster terdekat menggunakan pipeline terlatih `RobustScaler`, `PCA`, dan `K-Means` berbasis jarak *centroid* terdekat.

![Gambar 4. Pemetaan rata-rata pengeluaran terhadap frekuensi transaksi tiap segmen beserta garis acuan rata-rata populasi.](figures/fig2_value_vs_engagement.png)

![Gambar 5. Perbandingan sebaran pendapatan tahunan dan total pengeluaran per klaster setelah pembersihan pencilan ekstrem $666.666.](figures/fig4_income_spent_boxplot.png)

*(Slot Lampiran Tangkapan Layar Dashboard Streamlit v3 pada dokumen `.docx`)*

### 4.3 Ringkasan Tautan Luaran dan Perangkat Pengembang
Seluruh tautan evolusi dashboard (mulai dari versi awal hingga versi perbaikan UAS), perangkat lunak yang digunakan, tautan video presentasi hibrida, serta dek presentasi Canva tercantum pada Tabel 6.

**Tabel 6.** Daftar Tautan Luaran Tugas, Materi Presentasi, dan Spesifikasi Perangkat Pengembang

| Komponen Luaran | Tautan / Keterangan Teknis |
| :--- | :--- |
| Dashboard Awal (v1 — branch `main`) | `https://absd-customer-seg.streamlit.app/` |
| Dashboard Penugasan 2 (v2 — branch `feat/storytelling-with-data-refactor`) | `https://customer-seg-after.streamlit.app/` |
| Dashboard UAS Final (v3 — branch `feat/uas-final-refactor`) | `[ISI TAUTAN STREAMLIT COMMUNITY CLOUD VERSI UAS FINAL]` |
| Perangkat Pengembang (*Tools* Dashboard) | Python 3.13, Streamlit (antarmuka web 1.44+), Plotly 6.1.1 (grafik interaktif dua tema), Scikit-Learn 1.7.2 (`RobustScaler`, `PCA`, `K-Means`), SciPy 1.16.3 (uji inferensia), Pandas, NumPy, Joblib, Matplotlib (figur 300-DPI), dan Streamlit Community Cloud. |
| Video Presentasi ($\le$ 10 Menit) | `[ISI TAUTAN YOUTUBE / GOOGLE DRIVE — FORMAT HIBRIDA SLIDE CANVA 12 HALAMAN + LIVE DEMO 4 TAB (~8 MENIT 30 DETIK)]` |
| Dek Presentasi (PPT / Poster) | Tautan Canva (12 Slide Executive Light, 16:9): `https://canva.link/p1fwe3p4z3vxfmk` \| File ekspor lokal: `Presentasi_UAS_Canva_12Slide.pptx`. |

---

## BAB V — REKOMENDASI STRATEGIS DAN PENUTUP

### 5.1 Rekomendasi Strategi Bisnis Berbasis Bukti
Berdasarkan profil perilaku dan temuan uji statistik pada Bab III, strategi alokasi anggaran pemasaran dirumuskan secara berbeda untuk tiap segmen sebagaimana diringkas pada Tabel 7. Pada Cluster 1 dan Cluster 2 yang berkontribusi `68,3%` terhadap total pendapatan, perusahaan disarankan mengutamakan perlindungan margin dan retensi personal melalui katalog eksklusif, paket produk Wine serta Daging premium, serta layanan toko fisik tanpa mengandalkan diskon umum. Mengingat temuan `Recency` yang seragam ($p = 0{,}956$), perlu diterapkan pemicu kampanye interaksi ulang otomatis begitu jeda transaksi pelanggan VIP melampaui ambang 45 hari.

Pada Cluster 3 (*Smart Veterans*, `24,1%` pendapatan) yang menunjukkan intensitas transaksi kupon tertinggi (rata-rata `4,34` kali), promo terkurasi diarahkan untuk menjaga perputaran persediaan produk kebutuhan rumah tangga dan keluarga dengan anak remaja. Sebaliknya, untuk Cluster 0 (`45,9%` populasi tetapi hanya `7,6%` pendapatan) dengan korelasi kunjungan situs web terhadap total belanja yang bernilai negatif ($\rho = -0{,}476$), belanja iklan digital berbayar mahal perlu dipangkas dan digantikan dengan otomasi surel berbiaya rendah guna mendorong konversi pembelian awal produk esensial.

**Tabel 7.** Matriks Prioritas Alokasi Fokus, Kanal Utama, Aksi Kunci, dan Indikator Keberhasilan

| Segmen | Prioritas (Porsi Rev.) | Kanal Utama | Aksi Kunci | Target Indikator (KPI) |
| :--- | :--- | :--- | :--- | :--- |
| C2: Absolute Sultans | Sangat Tinggi (`27,2%` Rev) | Katalog Eksklusif & Concierge VIP | Akses produk perdana, paket Wine & Daging, pencegahan jeda > 45 hari | Retensi VIP dan margin per transaksi |
| C1: Traditional Affluents | Sangat Tinggi (`41,0%` Rev) | Toko Fisik & Katalog | Layanan personal toko fisik, acara komunitas, pengingat belanja berkala | Frekuensi kunjungan toko dan *repeat purchase* |
| C3: Smart Veterans | Menengah (`24,1%` Rev) | Situs Web & Notifikasi Promo | Kupon terkurasi produk cepat laku, paket keluarga, poin loyalitas | Rasio konversi promo dan perputaran stok |
| C0: Budget-Conscious Browsers | Efisiensi Biaya (`7,6%` Rev) | Surel Otomatis Berbiaya Rendah | Pengurangan iklan berbayar, penawaran produk esensial bernilai ekonomis | Penurunan biaya akuisisi (CAC) dan konversi awal |

### 5.2 Kesimpulan
Penyempurnaan dashboard segmentasi pelanggan versi UAS berhasil memperbaiki akurasi fakta bisnis (koreksi porsi pendapatan C1 dan C2 dari klaim `>80%` menjadi `68,27%`), menjaga keutuhan distribusi melalui penyelarasan penyaringan pencilan pada `N = 2.213` pelanggan, serta memenuhi keempat prinsip visualisasi data melalui dukungan dua tema berstandar kontras WCAG AA dan empat halaman kerja non-tumpang-tindih. Uji inferensia non-parametrik memvalidasi separabilitas daya beli antarklaster secara tajam sekaligus mengungkap keseragaman jeda belanja terakhir sebagai risiko retensi utama yang perlu ditangani secara proaktif.

---

## LAMPIRAN — REFLEKSI PELAKSANAAN PROYEK KELOMPOK

Bagian lampiran ini disiapkan untuk menjawab pertanyaan evaluasi pelaksanaan proyek kelompok (Soal 3 butir a sampai e). Silakan mengganti seluruh bagian bertanda kurung siku di bawah ini sesuai catatan aktual kelompok Anda dan menyertakan berkas draf jurnal sebagai lampiran.

### A. Nomor Kelompok dan Tema Proyek (Soal 3a)
`[Lengkapi: Nomor kelompok Anda serta judul atau tema proyek kelompok yang dikerjakan pada mata kuliah Presentasi Data dan Storytelling.]`

### B. Peran Mahasiswa dalam Pengerjaan Tugas Kelompok (Soal 3b)
`[Lengkapi: Uraikan secara spesifik pembagian tugas dan kontribusi teknis maupun koordinasi Anda di dalam kelompok, seperti pengolahan data, pemodelan, perancangan visualisasi, penyusunan narasi, atau penulisan draf jurnal.]`

### C. Kendala Pelaksanaan dan Upaya Penyelesaian (Soal 3c)
`[Lengkapi: Jelaskan kendala teknis (misalnya pembersihan data, sinkronisasi fitur, atau deployment) maupun kendala non-teknis selama bekerja dalam kelompok beserta langkah mitigasi yang dilakukan.]`

### D. Status Penyusunan Draf Jurnal, Jurnal Tujuan, dan Lampiran (Soal 3d)
`[Lengkapi: Nyatakan status terkini penyusunan draf jurnal, tuliskan nama jurnal atau prosiding ilmiah yang dituju, serta lampirkan berkas draf jurnal tersebut bersama pengumpulan laporan UAS.]`

### E. Evaluasi Kelompok Lain Terbaik dan Alasan Pemilihan (Soal 3e)
`[Lengkapi: Sebutkan satu kelompok lain yang penjelasannya paling lengkap dan menarik, beserta alasan analitis berdasarkan kejelasan alur cerita data, kualitas visualisasi, ketajaman analisis, serta pembawaan presentasi.]`
