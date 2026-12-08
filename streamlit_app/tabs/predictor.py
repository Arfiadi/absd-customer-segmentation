"""
predictor.py — Tab 5: Simulasi Prediksi Pelanggan Baru (AKHIR CERITA — IMPLEMENTASI).

Menyediakan tombol 1-klik Muat Profil Contoh (4 persona terverifikasi) untuk
mempercepat demonstrasi operasional, menjalankan pipeline RobustScaler -> PCA -> KMeans,
serta menampilkan posisi pelanggan baru di atas sebaran 4 segmen.
"""

import pandas as pd
import streamlit as st

from config.settings import (
    CLUSTER_PERSONAS,
    EDUCATION_MAP,
    FEATURES_B,
    MARITAL_MAP,
    PREDICTOR_PRESETS,
    get_cluster_color,
)
from src.inference import predict_cluster
from src.visualizer import create_predictor_position_chart

_PRESET_KEY_FIELDS = [
    "Age", "Income", "Education", "Marital_Status", "Customer_Tenure",
    "Kidhome", "Teenhome", "MntWines", "MntFruits", "MntMeatProducts",
    "MntFishProducts", "MntSweetProducts", "MntGoldProds", "NumWebPurchases",
    "NumCatalogPurchases", "NumStorePurchases", "NumWebVisitsMonth", "Recency",
    "Total_Promos", "NumDealsPurchases", "Complain",
]


def _init_form_state(defaults: dict) -> None:
    """Menginisialisasi nilai default formulir di session_state jika belum ada."""
    init_values = {
        "Age": int(defaults.get("Age", 45)),
        "Income": int(defaults.get("Income", 51000)),
        "Education": "Graduation",
        "Marital_Status": "Married",
        "Customer_Tenure": int(defaults.get("Customer_Tenure", 350)),
        "Kidhome": int(defaults.get("Kidhome", 0)),
        "Teenhome": int(defaults.get("Teenhome", 0)),
        "MntWines": int(defaults.get("MntWines", 175)),
        "MntFruits": int(defaults.get("MntFruits", 8)),
        "MntMeatProducts": int(defaults.get("MntMeatProducts", 68)),
        "MntFishProducts": int(defaults.get("MntFishProducts", 12)),
        "MntSweetProducts": int(defaults.get("MntSweetProducts", 8)),
        "MntGoldProds": int(defaults.get("MntGoldProds", 25)),
        "NumWebPurchases": int(defaults.get("NumWebPurchases", 4)),
        "NumCatalogPurchases": int(defaults.get("NumCatalogPurchases", 2)),
        "NumStorePurchases": int(defaults.get("NumStorePurchases", 5)),
        "NumWebVisitsMonth": int(defaults.get("NumWebVisitsMonth", 6)),
        "Recency": int(defaults.get("Recency", 49)),
        "Total_Promos": int(defaults.get("Total_Promos", 0)),
        "NumDealsPurchases": int(defaults.get("NumDealsPurchases", 2)),
        "Complain": 0,
    }
    for k, v in init_values.items():
        state_key = f"pred_{k}"
        if state_key not in st.session_state:
            st.session_state[state_key] = v


def _apply_preset(preset_id: int) -> None:
    """Mengisi seluruh field formulir sesuai profil contoh segmen terpilih."""
    preset = PREDICTOR_PRESETS[preset_id]
    for field in _PRESET_KEY_FIELDS:
        st.session_state[f"pred_{field}"] = preset[field]
    st.session_state["active_preset_name"] = preset["label"]


def _render_prediction_result(cluster_id: int, theme_mode: str) -> None:
    """Merender kartu hasil prediksi segmen beserta rencana aksi prioritas."""
    persona = CLUSTER_PERSONAS[cluster_id]
    c_color = get_cluster_color(cluster_id, theme_mode)

    st.markdown(
        f"""
        <div class="callout-box" style="border-left: 5px solid {c_color}; text-align:left;">
            <h2 style="color:{c_color}; margin: 0 0 4px 0;">
                {persona['emoji']} Hasil Prediksi: Cluster {cluster_id} — {persona['name']}
            </h2>
            <p style="margin:0 0 10px 0; font-size:0.95rem; opacity:0.88;">
                {persona['subtitle']}
            </p>
            <p style="margin:0; line-height:1.6;">
                {persona['description']}
            </p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.markdown(f"<h4 style='color:{c_color};'>🎯 Rekomendasi Tindakan Prioritas</h4>", unsafe_allow_html=True)
    for action in persona["marketing_playbook"]:
        st.markdown(f"- {action}")


def render(df: pd.DataFrame, theme_mode: str = "dark") -> None:
    """Merender konten Tab 5: Simulasi Prediksi Pelanggan Baru."""
    st.markdown(
        """
        <div class="story-banner">
            <h4>🤖 Implementasi Operasional — Simulasi Prediksi Segmen Pelanggan Baru</h4>
            <p>
                Tim pemasaran atau layanan pelanggan dapat langsung mengklasifikasikan profil pelanggan baru ke salah satu
                dari 4 segmen menggunakan pipeline terlatih (<code>RobustScaler → PCA → KMeans</code>). Gunakan tombol
                <strong>Muat Profil Contoh</strong> untuk simulasi cepat atau ubah angka secara manual.
            </p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    numeric_df = df.select_dtypes(include="number")
    defaults = numeric_df.median().to_dict()
    _init_form_state(defaults)

    st.markdown("#### ⚡ Muat Profil Contoh (1-Klik)")
    preset_cols = st.columns(4)
    for idx, col in enumerate(preset_cols):
        with col:
            if st.button(PREDICTOR_PRESETS[idx]["label"], use_container_width=True, key=f"btn_preset_{idx}"):
                _apply_preset(idx)

    if "active_preset_name" in st.session_state:
        st.caption(f"Profil contoh aktif di formulir: **{st.session_state['active_preset_name']}**. Klik tombol prediksi di bawah untuk melihat hasilnya.")

    edu_options = list(EDUCATION_MAP.keys())
    mar_options = list(MARITAL_MAP.keys())

    with st.form("prediction_form", clear_on_submit=False):
        st.markdown("#### 👤 Data Demografis")
        demo_cols = st.columns(3)

        with demo_cols[0]:
            age = st.number_input("Usia (tahun)", min_value=18, max_value=115, step=1, key="pred_Age")
            income = st.number_input("Pendapatan Tahunan ($)", min_value=0, max_value=600_000, step=1000, key="pred_Income")

        with demo_cols[1]:
            education = st.selectbox("Tingkat Pendidikan", options=edu_options, key="pred_Education")
            marital = st.selectbox("Status Pernikahan", options=mar_options, key="pred_Marital_Status")

        with demo_cols[2]:
            kidhome = st.number_input("Jumlah Anak Kecil", min_value=0, max_value=5, step=1, key="pred_Kidhome")
            teenhome = st.number_input("Jumlah Remaja", min_value=0, max_value=5, step=1, key="pred_Teenhome")
            customer_tenure = st.number_input("Lama Bergabung (hari)", min_value=0, max_value=2000, step=10, key="pred_Customer_Tenure")

        st.markdown("---")
        st.markdown("#### 🛍️ Data Pengeluaran Produk ($)")
        spend_cols = st.columns(3)

        with spend_cols[0]:
            mnt_wines = st.number_input("Belanja Wine ($)", min_value=0, max_value=2000, step=10, key="pred_MntWines")
            mnt_fruits = st.number_input("Belanja Buah ($)", min_value=0, max_value=500, step=5, key="pred_MntFruits")

        with spend_cols[1]:
            mnt_meat = st.number_input("Belanja Daging ($)", min_value=0, max_value=2000, step=10, key="pred_MntMeatProducts")
            mnt_fish = st.number_input("Belanja Ikan ($)", min_value=0, max_value=500, step=5, key="pred_MntFishProducts")

        with spend_cols[2]:
            mnt_sweet = st.number_input("Belanja Kudapan ($)", min_value=0, max_value=500, step=5, key="pred_MntSweetProducts")
            mnt_gold = st.number_input("Belanja Produk Gold ($)", min_value=0, max_value=500, step=5, key="pred_MntGoldProds")

        st.markdown("---")
        st.markdown("#### 📊 Data Perilaku Pembelian &amp; Promosi")
        behav_cols = st.columns(4)

        with behav_cols[0]:
            web_purchases = st.number_input("Transaksi Website", min_value=0, max_value=50, step=1, key="pred_NumWebPurchases")
            catalog_purchases = st.number_input("Transaksi Katalog", min_value=0, max_value=50, step=1, key="pred_NumCatalogPurchases")

        with behav_cols[1]:
            store_purchases = st.number_input("Transaksi Toko Fisik", min_value=0, max_value=50, step=1, key="pred_NumStorePurchases")
            web_visits = st.number_input("Kunjungan Web / Bulan", min_value=0, max_value=30, step=1, key="pred_NumWebVisitsMonth")

        with behav_cols[2]:
            recency = st.number_input("Jeda Belanja Terakhir (hari)", min_value=0, max_value=200, step=1, key="pred_Recency")
            deals_purchases = st.number_input("Transaksi Diskon/Deals", min_value=0, max_value=30, step=1, key="pred_NumDealsPurchases")

        with behav_cols[3]:
            total_promos = st.number_input("Total Promo Diterima (0-6)", min_value=0, max_value=6, step=1, key="pred_Total_Promos")
            complain = st.selectbox(
                "Pernah Mengajukan Komplain?",
                options=[0, 1],
                format_func=lambda x: "Ya" if x == 1 else "Tidak",
                key="pred_Complain",
            )

        submitted = st.form_submit_button("🚀 Prediksi Segmen Pelanggan", use_container_width=True, type="primary")

    if submitted:
        input_data = {
            "Age": age,
            "Income": float(income),
            "Education_Level": EDUCATION_MAP.get(education, 1),
            "Living_With": MARITAL_MAP.get(marital, 0),
            "Customer_Tenure": customer_tenure,
            "Kidhome": kidhome,
            "Teenhome": teenhome,
            "MntWines": mnt_wines,
            "MntFruits": mnt_fruits,
            "MntMeatProducts": mnt_meat,
            "MntFishProducts": mnt_fish,
            "MntSweetProducts": mnt_sweet,
            "MntGoldProds": mnt_gold,
            "NumWebPurchases": web_purchases,
            "NumCatalogPurchases": catalog_purchases,
            "NumStorePurchases": store_purchases,
            "NumWebVisitsMonth": web_visits,
            "Recency": recency,
            "Total_Promos": total_promos,
            "NumDealsPurchases": deals_purchases,
            "Complain": complain,
        }

        input_df = pd.DataFrame([input_data])
        missing_features = [f for f in FEATURES_B if f not in input_df.columns]
        if missing_features:
            st.error(f"⚠️ Fitur berikut tidak tersedia: {missing_features}.")
            return

        with st.spinner("Menjalankan pipeline inferensi..."):
            cluster_id = predict_cluster(input_df)

        if cluster_id is not None:
            user_spent = float(mnt_wines + mnt_fruits + mnt_meat + mnt_fish + mnt_sweet + mnt_gold)
            user_purchases = float(web_purchases + catalog_purchases + store_purchases)
            st.success("✅ Prediksi berhasil dijalankan!")

            res_cols = st.columns([1.15, 1.0])
            with res_cols[0]:
                _render_prediction_result(cluster_id, theme_mode=theme_mode)
            with res_cols[1]:
                st.plotly_chart(
                    create_predictor_position_chart(
                        df,
                        user_spent=user_spent,
                        user_purchases=user_purchases,
                        predicted_cluster=cluster_id,
                        theme_mode=theme_mode,
                    ),
                    use_container_width=True,
                )
        else:
            st.error("❌ Terjadi kendala pada pemrosesan input. Periksa kembali rentang nilai numerik Anda.")
