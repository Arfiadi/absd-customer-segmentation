"""
app.py — Titik masuk utama aplikasi Customer Segmentation Analytics (Versi UAS).

Mengkonfigurasi halaman Streamlit, mengelola Dual-Theme (Mode Gelap / Terang WCAG AA),
memeriksa artefak ML & ringkasan pembersihan data (N = 2.213), dan mengorkestrasikan
5 tab beralur cerita data (Awal -> Tengah -> Akhir).
"""

import base64
import os
import sys

import streamlit as st

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from config.settings import (
    KMEANS_PATH,
    LAYOUT,
    PAGE_ICON,
    PAGE_TITLE,
    PCA_PATH,
    SCALER_PATH,
    get_theme,
)
from src.data_loader import get_data_cleaning_summary, load_customer_data
from tabs import dashboard, inference, predictor, profiling, recommendations

# ---------------------------------------------------------------------------
# Page Configuration
# ---------------------------------------------------------------------------
st.set_page_config(
    page_title=PAGE_TITLE,
    page_icon=PAGE_ICON,
    layout=LAYOUT,
    initial_sidebar_state="collapsed",
)

if "theme_mode" not in st.session_state:
    st.session_state["theme_mode"] = "dark"


def _inject_styles(theme_mode: str) -> None:
    """Menginjeksi CSS utama dan menimpa variabel :root sesuai mode tema aktif."""
    css_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "assets", "style.css")
    base_css = ""
    if os.path.exists(css_path):
        with open(css_path, "r", encoding="utf-8") as f:
            base_css = f.read()

    t = get_theme(theme_mode)
    theme_vars = f"""
    :root {{
        --bg-main: {t['bg_main']};
        --bg-secondary: {t['bg_secondary']};
        --bg-card: {t['bg_card']};
        --bg-card-alt: {t['bg_card_alt']};
        --bg-header-grad: {t['bg_header_grad']};
        --bg-banner: {t['bg_banner']};
        --text-primary: {t['text_primary']};
        --text-secondary: {t['text_secondary']};
        --text-muted: {t['text_muted']};
        --border-subtle: {t['border']};
        --border-strong: {t['border_strong']};
        --accent: {t['accent']};
        --accent-alt: {t['accent_alt']};
    }}
    """
    st.markdown(f"<style>{base_css}\n{theme_vars}</style>", unsafe_allow_html=True)


def _get_base64_of_bin_file(bin_file: str) -> str:
    with open(bin_file, "rb") as f:
        return base64.b64encode(f.read()).decode()


# ---------------------------------------------------------------------------
# Top Controls (Dual-Theme Toggle) & Header
# ---------------------------------------------------------------------------
header_cols = st.columns([4.2, 1.3], vertical_alignment="center")
with header_cols[1]:
    selected_theme_label = st.radio(
        "Mode Tampilan",
        options=["🌙 Mode Gelap", "☀️ Mode Terang"],
        index=0 if st.session_state["theme_mode"] == "dark" else 1,
        horizontal=True,
        label_visibility="collapsed",
        key="theme_selector",
    )
    st.session_state["theme_mode"] = "dark" if "Gelap" in selected_theme_label else "light"

theme_mode = st.session_state["theme_mode"]
_inject_styles(theme_mode)

logo_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "assets", "logo.png")
if os.path.exists(logo_path):
    logo_base64 = _get_base64_of_bin_file(logo_path)
    img_tag = (
        f'<img src="data:image/png;base64,{logo_base64}" '
        'style="width:42px; height:42px; border-radius:8px; margin-right:14px; object-fit:contain;">'
    )
else:
    img_tag = "📊 "

with header_cols[0]:
    st.markdown(
        f"""
        <div class="app-header">
            <h1 style="display:flex; align-items:center;">{img_tag} Customer Segmentation Analytics</h1>
            <p>Dashboard Intelijen Pelanggan Beralur Cerita Data (Awal → Tengah → Akhir) &amp; Validasi Inferensia</p>
        </div>
        """,
        unsafe_allow_html=True,
    )

# ---------------------------------------------------------------------------
# Sidebar — Model & Data Transparency
# ---------------------------------------------------------------------------
with st.sidebar:
    st.markdown("### ⚙️ Transparansi Model & Data")
    with st.expander("Arsitektur Model Clustering", expanded=True):
        st.markdown(
            """
            - **Algoritma:** K-Means Clustering (`K = 4`, Champion Model B)
            - **Preprocessing:** `RobustScaler` + `PCA` (21 fitur perilaku & demografi)
            - **Metrik Evaluasi:** Silhouette Score = `0,5012` | Davies-Bouldin Index = `0,7714`
            """
        )

    try:
        clean_info = get_data_cleaning_summary()
        with st.expander("Audit Pembersihan Data", expanded=True):
            st.markdown(
                f"""
                - **Data Mentah:** `{clean_info['raw_rows']:,}` baris
                - **Missing Income Dihapus:** `{clean_info['missing_rows']}` baris
                - **Outlier Ekstrem Dihapus:** `{clean_info['removed_outliers']}` baris (`Year_Birth < 1900` atau `Income >= $600k`)
                - **Populasi Valid:** **`{clean_info['clean_rows']:,}` pelanggan**
                """
            )
    except Exception:
        pass

    with st.expander("Tech Stack", expanded=False):
        st.markdown(
            "Python 3, Streamlit, Plotly, Scikit-Learn, SciPy (Uji Inferensia), Pandas, NumPy, Joblib."
        )

# ---------------------------------------------------------------------------
# Graceful Degradation — Check Model Artifacts & Load Data
# ---------------------------------------------------------------------------
missing_artifacts = []
for name, path in [
    ("RobustScaler", SCALER_PATH),
    ("PCA Model", PCA_PATH),
    ("KMeans Model", KMEANS_PATH),
]:
    if not os.path.exists(path):
        missing_artifacts.append(f"{name} ({os.path.basename(path)})")

if missing_artifacts:
    st.warning(
        "⚠️ **Artefak ML Pipeline Tidak Ditemukan**\n\n"
        f"File berikut tidak tersedia: {', '.join(missing_artifacts)}."
    )
    st.stop()

try:
    df = load_customer_data()
except FileNotFoundError:
    st.error("❌ **File data tidak ditemukan.** Pastikan `customer_clustered.csv` tersedia di direktori `data/`.")
    st.stop()
except Exception as e:
    st.error(f"❌ **Error saat memuat data:** {str(e)}")
    st.stop()

if "Cluster" not in df.columns:
    st.error("❌ Kolom 'Cluster' tidak dapat dihasilkan.")
    st.stop()

# ---------------------------------------------------------------------------
# 5-Tab Storytelling Orchestration (Awal -> Tengah -> Akhir)
# ---------------------------------------------------------------------------
tab1, tab2, tab3, tab4, tab5 = st.tabs([
    "1. Ringkasan Eksekutif",
    "2. Profil Segmen",
    "3. Validasi Statistik",
    "4. Rekomendasi Strategis",
    "5. Simulasi Prediksi",
])

with tab1:
    dashboard.render(df, theme_mode=theme_mode)

with tab2:
    profiling.render(df, theme_mode=theme_mode)

with tab3:
    inference.render(df, theme_mode=theme_mode)

with tab4:
    recommendations.render(df, theme_mode=theme_mode)

with tab5:
    predictor.render(df, theme_mode=theme_mode)
