"""
settings.py — Pusat konfigurasi aplikasi Customer Segmentation.

Menyimpan semua konstanta, path file, daftar fitur, mapping feature engineering,
token Dual-Theme (Dark/Light WCAG AA & colorblind-safe), label Bahasa Indonesia,
metadata persona cluster (terkalibrasi N = 2.213), dan preset simulasi prediksi.
"""

import os
from typing import Dict, List

# ---------------------------------------------------------------------------
# Path Configuration
# ---------------------------------------------------------------------------
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MODELS_DIR = os.path.join(BASE_DIR, "models")
DATA_DIR = os.path.join(BASE_DIR, "data")

SCALER_PATH = os.path.join(MODELS_DIR, "robust_scaler.pkl")
PCA_PATH = os.path.join(MODELS_DIR, "pca_model.pkl")
KMEANS_PATH = os.path.join(MODELS_DIR, "kmeans_champion.pkl")
DATA_PATH = os.path.join(DATA_DIR, "customer_clustered.csv")

# ---------------------------------------------------------------------------
# Feature Definitions
# ---------------------------------------------------------------------------
# 21 fitur Champion Model (Skenario B) — urutan harus sesuai PCA fit
FEATURES_B = [
    "Age", "Income", "Education_Level", "Living_With", "Customer_Tenure",
    "Kidhome", "Teenhome",
    "MntWines", "MntFruits", "MntMeatProducts", "MntFishProducts",
    "MntSweetProducts", "MntGoldProds",
    "NumWebPurchases", "NumCatalogPurchases", "NumStorePurchases",
    "NumWebVisitsMonth", "Recency",
    "Total_Promos", "NumDealsPurchases", "Complain",
]

# 28 fitur yang digunakan untuk fit RobustScaler (superset)
ALL_SCALER_FEATURES = [
    "NumStorePurchases", "Response", "Education_Level", "Age", "Recency",
    "Teenhome", "AcceptedCmp5", "Income", "NumWebPurchases", "AcceptedCmp2",
    "MntWines", "AcceptedCmp3", "MntGoldProds", "NumWebVisitsMonth",
    "MntMeatProducts", "MntFruits", "AcceptedCmp1", "NumDealsPurchases",
    "MntSweetProducts", "Kidhome", "AcceptedCmp4", "Complain", "Living_With",
    "Total_Promos", "NumCatalogPurchases", "MntFishProducts", "Total_Spent",
    "Customer_Tenure",
]

# Kolom pengeluaran per kategori produk
SPENDING_COLS = [
    "MntWines", "MntFruits", "MntMeatProducts",
    "MntFishProducts", "MntSweetProducts", "MntGoldProds",
]

# Kolom pembelian per kanal
PURCHASE_CHANNEL_COLS = [
    "NumWebPurchases", "NumCatalogPurchases", "NumStorePurchases",
]

# ---------------------------------------------------------------------------
# Feature Engineering Mappings & Human-Readable Indonesian Labels
# ---------------------------------------------------------------------------
EDUCATION_MAP = {
    "Basic": 0,
    "Graduation": 1,
    "2n Cycle": 2,
    "Master": 2,
    "PhD": 3,
}

EDUCATION_REVERSE_MAP = {0: "Dasar (Basic)", 1: "Sarjana (Graduation)", 2: "Magister (Master/2n Cycle)", 3: "Doktor (PhD)"}

MARITAL_MAP = {
    "Married": 1, "Together": 1,
    "Single": 0, "Divorced": 0, "Widow": 0, "Alone": 0,
    "Absurd": 0, "YOLO": 0,
}

PROMO_COLS = [
    "AcceptedCmp1", "AcceptedCmp2", "AcceptedCmp3",
    "AcceptedCmp4", "AcceptedCmp5", "Response",
]

FEATURE_LABELS_ID: Dict[str, str] = {
    "Total_Spent": "Total Pengeluaran ($)",
    "Income": "Pendapatan Tahunan ($)",
    "Total_Purchases": "Total Transaksi",
    "MntWines": "Belanja Wine ($)",
    "MntFruits": "Belanja Buah ($)",
    "MntMeatProducts": "Belanja Daging ($)",
    "MntFishProducts": "Belanja Ikan ($)",
    "MntSweetProducts": "Belanja Kudapan ($)",
    "MntGoldProds": "Belanja Produk Gold ($)",
    "NumStorePurchases": "Transaksi Toko Fisik",
    "NumWebPurchases": "Transaksi Website",
    "NumCatalogPurchases": "Transaksi Katalog",
    "NumDealsPurchases": "Transaksi Diskon/Deals",
    "NumWebVisitsMonth": "Kunjungan Web / Bulan",
    "Total_Promos": "Total Promo Diterima",
    "Customer_Tenure": "Lama Bergabung (Hari)",
    "Age": "Usia (Tahun)",
    "Recency": "Jeda Belanja Terakhir (Hari)",
    "Kidhome": "Jumlah Anak Kecil",
    "Teenhome": "Jumlah Remaja",
    "Total_Children": "Total Tanggungan Anak",
    "Education": "Tingkat Pendidikan",
    "Education_Level": "Tingkat Pendidikan",
    "Living_With": "Status Pasangan",
    "Complain": "Riwayat Komplain",
}

PRODUCT_SHORT_LABELS_ID: Dict[str, str] = {
    "MntWines": "Wine",
    "MntMeatProducts": "Daging",
    "MntGoldProds": "Gold",
    "MntFishProducts": "Ikan",
    "MntFruits": "Buah",
    "MntSweetProducts": "Kudapan",
}

# ---------------------------------------------------------------------------
# Dual-Theme Color & Contrast System (WCAG AA + Colorblind-Safe)
# ---------------------------------------------------------------------------
THEME_TOKENS: Dict[str, dict] = {
    "dark": {
        "mode": "dark",
        "label": "Mode Gelap",
        "bg_main": "#0E1117",
        "bg_secondary": "#161B26",
        "bg_card": "#1A2130",
        "bg_card_alt": "#141923",
        "bg_header_grad": "linear-gradient(135deg, #1A2234 0%, #0E1117 60%, #152232 100%)",
        "bg_banner": "linear-gradient(135deg, rgba(56, 189, 248, 0.14), rgba(45, 212, 191, 0.08))",
        "text_primary": "#F8FAFC",
        "text_secondary": "#CBD5E1",
        "text_muted": "#94A3B8",
        "border": "rgba(148, 163, 184, 0.24)",
        "border_strong": "rgba(56, 189, 248, 0.45)",
        "grid": "rgba(148, 163, 184, 0.14)",
        "zero_line": "rgba(148, 163, 184, 0.32)",
        "accent": "#38BDF8",
        "accent_alt": "#2DD4BF",
        "warning": "#FACC15",
        "danger": "#F97316",
        "muted_bar": "#475569",
        "muted_bar_soft": "rgba(148, 163, 184, 0.28)",
        "marker_outline": "#0E1117",
        "cluster_colors": {
            0: "#F97316",  # Vermilion / Orange (Okabe-Ito high-contrast dark)
            1: "#2DD4BF",  # Teal
            2: "#FACC15",  # Amber Gold
            3: "#60A5FA",  # Sky Blue
        },
        "heatmap_scale": [
            [0.0, "#1E293B"],
            [0.5, "#0284C7"],
            [1.0, "#2DD4BF"],
        ],
        "posthoc_scale": [
            [0.0, "#334155"],
            [0.5, "#0284C7"],
            [1.0, "#2DD4BF"],
        ],
        "legend_bg": "rgba(22, 27, 38, 0.85)",
    },
    "light": {
        "mode": "light",
        "label": "Mode Terang",
        "bg_main": "#F8FAFC",
        "bg_secondary": "#FFFFFF",
        "bg_card": "#FFFFFF",
        "bg_card_alt": "#F1F5F9",
        "bg_header_grad": "linear-gradient(135deg, #EFF6FF 0%, #FFFFFF 60%, #F0FDFA 100%)",
        "bg_banner": "linear-gradient(135deg, rgba(3, 105, 161, 0.08), rgba(13, 148, 136, 0.06))",
        "text_primary": "#0F172A",
        "text_secondary": "#334155",
        "text_muted": "#475569",
        "border": "rgba(15, 23, 42, 0.14)",
        "border_strong": "rgba(3, 105, 161, 0.40)",
        "grid": "rgba(15, 23, 42, 0.10)",
        "zero_line": "rgba(15, 23, 42, 0.28)",
        "accent": "#0369A1",
        "accent_alt": "#0D9488",
        "warning": "#B45309",
        "danger": "#C2410C",
        "muted_bar": "#CBD5E1",
        "muted_bar_soft": "rgba(100, 116, 139, 0.26)",
        "marker_outline": "#FFFFFF",
        "cluster_colors": {
            0: "#D95F02",  # Burnt Orange (ColorBrewer/Okabe-Ito light)
            1: "#0D9488",  # Deep Teal
            2: "#B45309",  # Deep Amber
            3: "#2563EB",  # Royal Blue
        },
        "heatmap_scale": [
            [0.0, "#F1F5F9"],
            [0.5, "#38BDF8"],
            [1.0, "#0F766E"],
        ],
        "posthoc_scale": [
            [0.0, "#E2E8F0"],
            [0.5, "#38BDF8"],
            [1.0, "#0F766E"],
        ],
        "legend_bg": "rgba(255, 255, 255, 0.90)",
    },
}


def get_theme(theme_mode: str = "dark") -> dict:
    """Mengembalikan kamus token warna untuk mode tema aktif ('dark' atau 'light')."""
    return THEME_TOKENS.get(theme_mode, THEME_TOKENS["dark"])


def get_cluster_color(cluster_id: int, theme_mode: str = "dark") -> str:
    """Mengembalikan warna cluster sesuai tema aktif."""
    theme = get_theme(theme_mode)
    return theme["cluster_colors"].get(int(cluster_id), theme["accent"])


# Backward compatibility list (dark palette order C0..C3)
CLUSTER_COLORS: List[str] = [
    THEME_TOKENS["dark"]["cluster_colors"][i] for i in range(4)
]

# ---------------------------------------------------------------------------
# Cluster Persona Metadata (Terkalibrasi N = 2.213)
# ---------------------------------------------------------------------------
CLUSTER_PERSONAS = {
    0: {
        "name": "Budget-Conscious Browsers",
        "short_name": "C0: Browser",
        "subtitle": "Segmen Pasar Massal",
        "emoji": "🛒",
        "color": CLUSTER_COLORS[0],
        "description": (
            "Kelompok pelanggan terbesar (45,9% populasi) yang aktif mengunjungi website "
            "(rata-rata 6,26x/bulan) namun tingkat konversi transaksi sangat rendah (rata-rata "
            "belanja $101/pelanggan) dan respon promosi kecil (0,16). Fokus pada produk esensial ekonomis."
        ),
        "marketing_playbook": [
            "Tawarkan paket produk esensial berharga ekonomis untuk memicu transaksi awal.",
            "Gunakan notifikasi otomatis atau email berbiaya rendah untuk edukasi nilai produk.",
            "Arahkan kampanye ke kebutuhan dasar melalui promo kilat berkala.",
        ],
        "retention_strategies": [
            "Gamifikasi kunjungan website dengan poin reward berbatas biaya.",
            "Sampel produk ukuran mini untuk membangun kebiasaan belanja berulang.",
            "Konten edukatif berbasis nilai guna (value-for-money) dibanding diskon besar.",
        ],
        "omnichannel": [
            "📱 Notifikasi Aplikasi — Biaya akuisisi rendah, jangkauan luas.",
            "📧 Otomatisasi Email — Konten edukasi terstruktur, hindari iklan berbayar mahal.",
            "🌐 Retargeting Terbatas — Fokus pada produk kebutuhan pokok.",
        ],
    },
    1: {
        "name": "Traditional Affluents",
        "short_name": "C1: Affluent",
        "subtitle": "Pelanggan Loyal Toko Fisik",
        "emoji": "🏪",
        "color": CLUSTER_COLORS[1],
        "description": (
            "Penggerak pendapatan terbesar secara total (41,0% total revenue) dan trafik utama "
            "toko fisik (rata-rata 8,56 transaksi toko). Konsisten berbelanja produk premium "
            "seperti Wine ($504 median) dan Daging ($292 median) tanpa bergantung pada kupon diskon."
        ),
        "marketing_playbook": [
            "Tingkatkan pengalaman belanja langsung di toko fisik (layanan personal & area prioritas).",
            "Optimalkan penataan produk unggulan Wine dan Daging untuk mendorong pembelian impulsif.",
            "Selenggarakan acara komunitas eksklusif (wine tasting atau preview menu musiman).",
        ],
        "retention_strategies": [
            "Program loyalitas bertingkat dengan manfaat layanan di toko dan prioritas stok.",
            "Kirim pengingat personal berbasis jeda belanja (mitigasi risiko pasif/dormancy).",
            "Undangan khusus peluncuran koleksi produk premium terbaru.",
        ],
        "omnichannel": [
            "🏬 Pengalaman Toko Fisik — Kanal utama, jaga kualitas layanan staf.",
            "📬 Katalog Cetak Premium — Kurasi produk unggulan berkualitas tinggi.",
            "📧 Email Personal — Rekomendasi produk sesuai riwayat belanja.",
        ],
    },
    2: {
        "name": "Absolute Sultans",
        "short_name": "C2: Sultan",
        "subtitle": "Mesin Profit Utama (High-Value)",
        "emoji": "👑",
        "color": CLUSTER_COLORS[2],
        "description": (
            "Segmen paling bernilai dengan rata-rata pengeluaran tertinggi ($1.525/pelanggan) dan "
            "respon kampanye tertinggi (0,98), namun sensitivitas diskon paling rendah (1,29 transaksi deals). "
            "Menyumbang 27,2% revenue meski populasinya hanya 10,8%."
        ),
        "marketing_playbook": [
            "Akses awal eksklusif (early access) untuk koleksi terbatas dan pengiriman prioritas.",
            "Penawaran paket kurasi premium (Wine, Daging, dan produk gourmet) tanpa potongan harga massal.",
            "Komunikasi personal bernada apresiasi untuk menjaga margin profit tetap maksimal.",
        ],
        "retention_strategies": [
            "Layanan pendamping akun khusus (dedicated concierge) untuk pelanggan bernilai tertinggi.",
            "Deteksi dini jeda belanja (Recency > 45 hari) dengan sentuhan layanan VIP proaktif.",
            "Apresiasi non-diskon (hadiah kejutan pada pencapaian transaksi tahunan).",
        ],
        "omnichannel": [
            "📞 Kontak Personal — Jalur layanan langsung untuk pelanggan VIP.",
            "📬 Katalog Eksklusif — Materi kurasi produk bernilai tinggi.",
            "🌐 Pengalaman Omnichannel Mulus — Integrasi pemesanan katalog, web, dan toko fisik.",
        ],
    },
    3: {
        "name": "Smart Veterans",
        "short_name": "C3: Veteran",
        "subtitle": "Pelanggan Senior Pemburu Diskon",
        "emoji": "🎯",
        "color": CLUSTER_COLORS[3],
        "description": (
            "Pelanggan dengan masa bergabung terlama (rata-rata 419 hari) yang sangat responsif "
            "terhadap potongan harga (transaksi diskon tertinggi: 4,34). Aktif menelusuri website "
            "(6,38x/bulan) untuk berburu penawaran sebelum membeli."
        ),
        "marketing_playbook": [
            "Kupon diskon terarah untuk mempercepat perputaran stok pada kategori produk tertentu.",
            "Paket promo bundling hemat untuk kebutuhan rumah tangga dengan anak remaja.",
            "Penawaran khusus hari jadi keanggotaan (anniversary voucher).",
        ],
        "retention_strategies": [
            "Program poin loyalitas yang dapat ditukar menjadi potongan harga langsung.",
            "Notifikasi awal menjelang periode flash sale dan cuci gudang.",
            "Bonus rujukan (referral) bagi pelanggan lama yang mengajak pembeli baru.",
        ],
        "omnichannel": [
            "🌐 Website — Kanal utama untuk membandingkan promo dan kupon aktif.",
            "📱 Notifikasi Promo Real-Time — Memicu kunjungan kembali saat ada penawaran baru.",
            "📧 Newsletter Mingguan — Sorotan penawaran terbaik dan kupon terkurasi.",
        ],
    },
}

# ---------------------------------------------------------------------------
# Preset Profil Pelanggan untuk Demo Live Predictor (Terverifikasi -> C0..C3)
# ---------------------------------------------------------------------------
PREDICTOR_PRESETS: Dict[int, dict] = {
    0: {
        "label": "🛒 Profil C0: Browser",
        "Age": 42, "Income": 34733, "Education": "Graduation", "Marital_Status": "Married",
        "Customer_Tenure": 298, "Kidhome": 1, "Teenhome": 0,
        "MntWines": 21, "MntFruits": 2, "MntMeatProducts": 14,
        "MntFishProducts": 3, "MntSweetProducts": 2, "MntGoldProds": 9,
        "NumWebPurchases": 2, "NumCatalogPurchases": 0, "NumStorePurchases": 3,
        "NumWebVisitsMonth": 7, "Recency": 49, "Total_Promos": 0,
        "NumDealsPurchases": 2, "Complain": 0,
    },
    1: {
        "label": "🏪 Profil C1: Affluent",
        "Age": 47, "Income": 71488, "Education": "Graduation", "Marital_Status": "Married",
        "Customer_Tenure": 390, "Kidhome": 0, "Teenhome": 0,
        "MntWines": 504, "MntFruits": 40, "MntMeatProducts": 292,
        "MntFishProducts": 64, "MntSweetProducts": 43, "MntGoldProds": 53,
        "NumWebPurchases": 5, "NumCatalogPurchases": 5, "NumStorePurchases": 9,
        "NumWebVisitsMonth": 3, "Recency": 51, "Total_Promos": 0,
        "NumDealsPurchases": 1, "Complain": 0,
    },
    2: {
        "label": "👑 Profil C2: Sultan",
        "Age": 43, "Income": 77475, "Education": "Graduation", "Marital_Status": "Married",
        "Customer_Tenure": 391, "Kidhome": 0, "Teenhome": 0,
        "MntWines": 546, "MntFruits": 104, "MntMeatProducts": 488,
        "MntFishProducts": 138, "MntSweetProducts": 107, "MntGoldProds": 76,
        "NumWebPurchases": 5, "NumCatalogPurchases": 6, "NumStorePurchases": 8,
        "NumWebVisitsMonth": 2, "Recency": 50, "Total_Promos": 1,
        "NumDealsPurchases": 1, "Complain": 0,
    },
    3: {
        "label": "🎯 Profil C3: Veteran",
        "Age": 48, "Income": 55604, "Education": "Graduation", "Marital_Status": "Married",
        "Customer_Tenure": 449, "Kidhome": 0, "Teenhome": 1,
        "MntWines": 378, "MntFruits": 8, "MntMeatProducts": 96,
        "MntFishProducts": 11, "MntSweetProducts": 8, "MntGoldProds": 40,
        "NumWebPurchases": 6, "NumCatalogPurchases": 2, "NumStorePurchases": 7,
        "NumWebVisitsMonth": 7, "Recency": 50, "Total_Promos": 0,
        "NumDealsPurchases": 4, "Complain": 0,
    },
}

# ---------------------------------------------------------------------------
# UI Configuration
# ---------------------------------------------------------------------------
PAGE_TITLE = "Customer Segmentation Analytics"
PAGE_ICON = "📊"
LAYOUT = "wide"
