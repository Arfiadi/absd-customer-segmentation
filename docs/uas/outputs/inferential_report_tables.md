# Ringkasan Output Analisis Inferensia (N = 2,213)

- Data mentah: `2240`, missing: `24`, outlier dihapus: `3`, valid: `2213`

## 1. Ringkasan Segmen

|   Cluster |   Jumlah_Pelanggan |   Total_Revenue |   Mean_Spent |   Median_Spent |   Mean_Income |   Median_Income |   Mean_Purchases |   Mean_Store |   Mean_Web |   Mean_Catalog |   Mean_Deals |   Mean_Web_Visits |   Mean_Promos |   Mean_Recency |   Mean_Tenure |   Populasi_Pct |   Revenue_Pct |
|----------:|-------------------:|----------------:|-------------:|---------------:|--------------:|----------------:|-----------------:|-------------:|-----------:|---------------:|-------------:|------------------:|--------------:|---------------:|--------------:|---------------:|--------------:|
|         0 |               1016 |          102581 |      100.966 |           63.5 |       35654.7 |         34733   |          5.96358 |      3.30906 |    2.09941 |       0.555118 |      1.86516 |           6.26378 |      0.15748  |        49.0994 |       311.653 |          45.91 |          7.64 |
|         1 |                477 |          551180 |     1155.51  |         1105   |       71267.3 |         71488   |         19.3795  |      8.57442 |    5.54717 |       5.25786  |      1.79036 |           3.53669 |      0.740042 |        49.5409 |       371.147 |          21.55 |         41.03 |
|         2 |                240 |          365934 |     1524.72  |         1495   |       77132.1 |         77475   |         19.7625  |      8.41667 |    5.3375  |       6.00833  |      1.29583 |           2.75833 |      0.979167 |        48.9167 |       365.829 |          10.85 |         27.24 |
|         3 |                480 |          323647 |      674.265 |          590.5 |       54662.9 |         55603.5 |         16.1604  |      7.02917 |    6.21875 |       2.9125   |      4.33958 |           6.38125 |      0.510417 |        48.4875 |       419.202 |          21.69 |         24.09 |

## 2. Uji Prasyarat & Kruskal-Wallis

| Fitur               | Label                        | Tipe_Validasi                    |   Shapiro_Min_p | Normal   |   Levene_Stat |     Levene_p | Homogen   |   Kruskal_H |      p_value | Signifikan   |   Epsilon_Sq | Kategori_Efek    |
|:--------------------|:-----------------------------|:---------------------------------|----------------:|:---------|--------------:|-------------:|:----------|------------:|-------------:|:-------------|-------------:|:-----------------|
| Total_Spent         | Total Pengeluaran ($)        | Validasi Eksternal (di luar PCA) |     6.09648e-38 | False    |    339.422    | 3.02317e-181 | False     | 1744.48     | 0            | True         |    0.788357  | Sangat Besar     |
| MntMeatProducts     | Belanja Daging ($)           | Fitur Pembentuk Model (PCA)      |     5.72343e-38 | False    |    402.992    | 9.23023e-209 | False     | 1678.57     | 0            | True         |    0.758519  | Sangat Besar     |
| Total_Purchases     | Total Transaksi              | Validasi Eksternal (di luar PCA) |     3.04936e-26 | False    |     87.8484   | 1.06177e-53  | False     | 1612.62     | 0            | True         |    0.728664  | Sangat Besar     |
| NumCatalogPurchases | Transaksi Katalog            | Fitur Pembentuk Model (PCA)      |     3.63142e-39 | False    |    133.879    | 1.08772e-79  | False     | 1567.24     | 0            | True         |    0.70812   | Sangat Besar     |
| MntWines            | Belanja Wine ($)             | Fitur Pembentuk Model (PCA)      |     5.96285e-43 | False    |    359.938    | 2.67412e-190 | False     | 1493.66     | 0            | True         |    0.674813  | Sangat Besar     |
| Income              | Pendapatan Tahunan ($)       | Fitur Pembentuk Model (PCA)      |     1.01027e-27 | False    |      7.12362  | 9.23909e-05  | False     | 1447.84     | 0            | True         |    0.65407   | Sangat Besar     |
| NumStorePurchases   | Transaksi Toko Fisik         | Fitur Pembentuk Model (PCA)      |     8.20957e-32 | False    |    271.998    | 3.11873e-150 | False     | 1329.61     | 5.5389e-288  | True         |    0.600547  | Sangat Besar     |
| NumWebPurchases     | Transaksi Website            | Fitur Pembentuk Model (PCA)      |     2.83784e-27 | False    |     84.9817   | 4.90902e-52  | False     | 1201.52     | 3.42405e-260 | True         |    0.542564  | Sangat Besar     |
| NumWebVisitsMonth   | Kunjungan Web / Bulan        | Fitur Pembentuk Model (PCA)      |     3.04653e-24 | False    |      3.52132  | 0.0144843    | False     |  769.06     | 2.21889e-166 | True         |    0.346791  | Besar            |
| NumDealsPurchases   | Transaksi Diskon/Deals       | Fitur Pembentuk Model (PCA)      |     3.02246e-32 | False    |    106.44     | 2.3049e-64   | False     |  671.345    | 3.43026e-145 | True         |    0.302555  | Besar            |
| Total_Promos        | Total Promo Diterima         | Fitur Pembentuk Model (PCA)      |     1.70006e-49 | False    |    106.45     | 2.27472e-64  | False     |  235.29     | 9.93339e-51  | True         |    0.105156  | Sedang           |
| Age                 | Usia (Tahun)                 | Fitur Pembentuk Model (PCA)      |     5.11354e-13 | False    |     15.2268   | 8.28869e-10  | False     |  109.634    | 1.3156e-23   | True         |    0.0482725 | Kecil            |
| Customer_Tenure     | Lama Bergabung (Hari)        | Fitur Pembentuk Model (PCA)      |     1.65835e-17 | False    |      2.99916  | 0.0295414    | False     |   98.0331   | 4.11494e-21  | True         |    0.0430209 | Kecil            |
| Recency             | Jeda Belanja Terakhir (Hari) | Fitur Pembentuk Model (PCA)      |     1.37437e-17 | False    |      0.302311 | 0.82375      | True      |    0.323131 | 0.955621     | False        |    0         | Tidak Signifikan |

## 3. Uji Chi-Square Kategorik

| Fitur          | Label                 | Tipe_Validasi                    |      Chi2 |   df |      p_value |   p_MonteCarlo |    p_Efektif |   Cramers_V |   Min_Expected | Catatan_Asumsi                                               | Signifikan   |
|:---------------|:----------------------|:---------------------------------|----------:|-----:|-------------:|---------------:|-------------:|------------:|---------------:|:-------------------------------------------------------------|:-------------|
| Total_Children | Total Tanggungan Anak | Validasi Eksternal (di luar PCA) | 802.493   |    9 | 6.17816e-167 |     nan        | 6.17816e-167 |   0.347672  |        5.4225  | Asumsi frekuensi harapan >= 5 terpenuhi                      | True         |
| Education      | Tingkat Pendidikan    | Fitur Pembentuk Model (PCA)      | 136.976   |   12 | 2.43974e-23  |     nan        | 2.43974e-23  |   0.143638  |        5.8563  | Asumsi frekuensi harapan >= 5 terpenuhi                      | True         |
| Complain       | Riwayat Komplain      | Fitur Pembentuk Model (PCA)      |   4.06651 |    3 | 0.254371     |       0.388461 | 0.388461     |   0.0428667 |        2.27745 | Min expected < 5; diverifikasi Monte Carlo (10.000 simulasi) | False        |
| Living_With    | Status Pasangan       | Fitur Pembentuk Model (PCA)      |   2.26376 |    3 | 0.519499     |     nan        | 0.519499     |   0.0319834 |       85.1333  | Asumsi frekuensi harapan >= 5 terpenuhi                      | False        |

## 4. Korelasi Rank Spearman

| Pasangan                                    | Variabel_X        | Variabel_Y   |   Spearman_rho |      p_value | Signifikan   |
|:--------------------------------------------|:------------------|:-------------|---------------:|-------------:|:-------------|
| Frekuensi Transaksi vs Total Pengeluaran    | Total_Purchases   | Total_Spent  |      0.910162  | 0            | True         |
| Pendapatan Tahunan vs Total Pengeluaran     | Income            | Total_Spent  |      0.85311   | 0            | True         |
| Jumlah Tanggungan Anak vs Total Pengeluaran | Total_Children    | Total_Spent  |     -0.483852  | 3.08065e-130 | True         |
| Kunjungan Web/Bulan vs Total Pengeluaran    | NumWebVisitsMonth | Total_Spent  |     -0.47583   | 1.98531e-125 | True         |
| Transaksi Diskon/Deals vs Total Pengeluaran | NumDealsPurchases | Total_Spent  |     -0.0151085 | 0.477469     | False        |

## 5. Post-Hoc Mann-Whitney U (Holm-Bonferroni) — 6 Fitur Utama

| Fitur             | Label                        | Pasangan   |   Cluster_A |   Cluster_B |   Median_A |   Median_B |   Selisih_Median |   MannWhitney_U |        p_raw |   Rank_Biserial_r |   p_adj_Holm | Signifikan   |
|:------------------|:-----------------------------|:-----------|------------:|------------:|-----------:|-----------:|-----------------:|----------------:|-------------:|------------------:|-------------:|:-------------|
| Total_Spent       | Total Pengeluaran ($)        | C0 vs C1   |           0 |           1 |       63.5 |     1105   |          -1041.5 |           935   | 5.18087e-212 |        0.996141   | 3.10852e-211 | True         |
| Total_Spent       | Total Pengeluaran ($)        | C0 vs C2   |           0 |           2 |       63.5 |     1495   |          -1431.5 |            36   | 1.65672e-128 |        0.999705   | 6.6269e-128  | True         |
| Total_Spent       | Total Pengeluaran ($)        | C0 vs C3   |           0 |           3 |       63.5 |      590.5 |           -527   |         10692.5 | 2.54051e-196 |        0.95615    | 1.27025e-195 | True         |
| Total_Spent       | Total Pengeluaran ($)        | C1 vs C2   |           1 |           2 |     1105   |     1495   |           -390   |         30839.5 | 6.29712e-24  |        0.461225   | 6.29712e-24  | True         |
| Total_Spent       | Total Pengeluaran ($)        | C1 vs C3   |           1 |           3 |     1105   |      590.5 |            514.5 |        185578   | 4.25876e-62  |       -0.621047   | 8.51753e-62  | True         |
| Total_Spent       | Total Pengeluaran ($)        | C2 vs C3   |           2 |           3 |     1495   |      590.5 |            904.5 |        108110   | 3.78422e-82  |       -0.876918   | 1.13527e-81  | True         |
| Income            | Pendapatan Tahunan ($)       | C0 vs C1   |           0 |           1 |    34733   |    71488   |         -36755   |         16007   | 1.30604e-186 |        0.933942   | 7.83622e-186 | True         |
| Income            | Pendapatan Tahunan ($)       | C0 vs C2   |           0 |           2 |    34733   |    77475   |         -42742   |          2891   | 1.20679e-122 |        0.976288   | 6.03393e-122 | True         |
| Income            | Pendapatan Tahunan ($)       | C0 vs C3   |           0 |           3 |    34733   |    55603.5 |         -20870.5 |         67100   | 1.1302e-113  |        0.72482    | 4.5208e-113  | True         |
| Income            | Pendapatan Tahunan ($)       | C1 vs C2   |           1 |           2 |    71488   |    77475   |          -5987   |         40062.5 | 5.2689e-11   |        0.300096   | 5.2689e-11   | True         |
| Income            | Pendapatan Tahunan ($)       | C1 vs C3   |           1 |           3 |    71488   |    55603.5 |          15884.5 |        193036   | 2.12001e-75  |       -0.686198   | 4.24001e-75  | True         |
| Income            | Pendapatan Tahunan ($)       | C2 vs C3   |           2 |           3 |    77475   |    55603.5 |          21871.5 |        107645   | 1.12389e-80  |       -0.868837   | 3.37166e-80  | True         |
| Total_Purchases   | Total Transaksi              | C0 vs C1   |           0 |           1 |        5   |       19   |            -14   |          2436   | 5.68893e-211 |        0.989947   | 3.41336e-210 | True         |
| Total_Purchases   | Total Transaksi              | C0 vs C2   |           0 |           2 |        5   |       20   |            -15   |           813   | 1.8709e-128  |        0.993332   | 7.48358e-128 | True         |
| Total_Purchases   | Total Transaksi              | C0 vs C3   |           0 |           3 |        5   |       16   |            -11   |         13967.5 | 2.33519e-192 |        0.942719   | 1.1676e-191  | True         |
| Total_Purchases   | Total Transaksi              | C1 vs C2   |           1 |           2 |       19   |       20   |             -1   |         53983   | 0.212282     |        0.0569008  | 0.212282     | False        |
| Total_Purchases   | Total Transaksi              | C1 vs C3   |           1 |           3 |       19   |       16   |              3   |        158951   | 1.96288e-25  |       -0.388461   | 5.88863e-25  | True         |
| Total_Purchases   | Total Transaksi              | C2 vs C3   |           2 |           3 |       20   |       16   |              4   |         83667   | 3.14475e-23  |       -0.452552   | 6.2895e-23   | True         |
| NumDealsPurchases | Transaksi Diskon/Deals       | C0 vs C1   |           0 |           1 |        2   |        1   |              1   |        274550   | 7.17931e-06  |       -0.133027   | 7.17931e-06  | True         |
| NumDealsPurchases | Transaksi Diskon/Deals       | C0 vs C2   |           0 |           2 |        2   |        1   |              1   |        167364   | 1.53875e-22  |       -0.37274    | 4.61624e-22  | True         |
| NumDealsPurchases | Transaksi Diskon/Deals       | C0 vs C3   |           0 |           3 |        2   |        4   |             -2   |         80842   | 5.74342e-103 |        0.668463   | 3.44605e-102 | True         |
| NumDealsPurchases | Transaksi Diskon/Deals       | C1 vs C2   |           1 |           2 |        1   |        1   |              0   |         70198   | 7.16145e-09  |       -0.22638    | 1.43229e-08  | True         |
| NumDealsPurchases | Transaksi Diskon/Deals       | C1 vs C3   |           1 |           3 |        1   |        4   |             -3   |         35243   | 2.46277e-80  |        0.692147   | 1.23139e-79  | True         |
| NumDealsPurchases | Transaksi Diskon/Deals       | C2 vs C3   |           2 |           3 |        1   |        4   |             -3   |         10636.5 | 1.05755e-73  |        0.815339   | 4.23019e-73  | True         |
| NumWebVisitsMonth | Kunjungan Web / Bulan        | C0 vs C1   |           0 |           1 |        7   |        3   |              4   |        403908   | 6.98268e-98  |       -0.666867   | 4.18961e-97  | True         |
| NumWebVisitsMonth | Kunjungan Web / Bulan        | C0 vs C2   |           0 |           2 |        7   |        2   |              5   |        219028   | 4.71631e-84  |       -0.79649    | 2.35816e-83  | True         |
| NumWebVisitsMonth | Kunjungan Web / Bulan        | C0 vs C3   |           0 |           3 |        7   |        7   |              0   |        238826   | 0.513266     |        0.0205606  | 0.513266     | False        |
| NumWebVisitsMonth | Kunjungan Web / Bulan        | C1 vs C2   |           1 |           2 |        3   |        2   |              1   |         70514.5 | 2.64096e-07  |       -0.23191    | 5.28193e-07  | True         |
| NumWebVisitsMonth | Kunjungan Web / Bulan        | C1 vs C3   |           1 |           3 |        3   |        7   |             -4   |         36476.5 | 1.76861e-75  |        0.681372   | 7.07443e-75  | True         |
| NumWebVisitsMonth | Kunjungan Web / Bulan        | C2 vs C3   |           2 |           3 |        2   |        7   |             -5   |         10897.5 | 1.24143e-71  |        0.810807   | 3.72428e-71  | True         |
| Recency           | Jeda Belanja Terakhir (Hari) | C0 vs C1   |           0 |           1 |       49   |       51   |             -2   |        240154   | 0.780842     |        0.00892017 | 1            | False        |
| Recency           | Jeda Belanja Terakhir (Hari) | C0 vs C2   |           0 |           2 |       49   |       50   |             -1   |        122144   | 0.964724     |       -0.00183727 | 1            | False        |
| Recency           | Jeda Belanja Terakhir (Hari) | C0 vs C3   |           0 |           3 |       49   |       50   |             -1   |        246828   | 0.701641     |       -0.012256   | 1            | False        |
| Recency           | Jeda Belanja Terakhir (Hari) | C1 vs C2   |           1 |           2 |       51   |       50   |              1   |         57853.5 | 0.8148       |       -0.010718   | 1            | False        |
| Recency           | Jeda Belanja Terakhir (Hari) | C1 vs C3   |           1 |           3 |       51   |       50   |              1   |        116946   | 0.56413      |       -0.0215409  | 1            | False        |
| Recency           | Jeda Belanja Terakhir (Hari) | C2 vs C3   |           2 |           3 |       50   |       50   |              0   |         58049.5 | 0.864478     |       -0.00780382 | 1            | False        |
