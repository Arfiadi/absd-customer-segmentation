"""
dashboard.py — Tab 1: Ringkasan Eksekutif (AWAL CERITA).

Menampilkan Big Idea dinamis dari data bersih (N = 2.213), KPI makro bisnis,
kontrol Sorot Fokus Segmen interaktif, serta 4 visualisasi ringkas bebas clutter.
"""

import pandas as pd
import streamlit as st

from config.settings import CLUSTER_PERSONAS
from src.visualizer import (
    create_cluster_bar,
    create_product_composition_bar,
    create_revenue_bar,
    create_value_engagement_scatter,
)


def render(df: pd.DataFrame, theme_mode: str = "dark") -> None:
    """Merender konten Tab 1: Ringkasan Eksekutif (Awal Cerita)."""
    total_customers = len(df)
    total_rev = float(df["Total_Spent"].sum()) if "Total_Spent" in df.columns else 1.0

    c12_mask = df["Cluster"].isin([1, 2])
    c0_mask = df["Cluster"] == 0

    c12_pop_pct = float(c12_mask.mean() * 100)
    c12_rev = float(df.loc[c12_mask, "Total_Spent"].sum())
    c12_rev_pct = (c12_rev / total_rev * 100) if total_rev > 0 else 0.0

    c0_pop_pct = float(c0_mask.mean() * 100)
    c0_rev = float(df.loc[c0_mask, "Total_Spent"].sum())
    c0_rev_pct = (c0_rev / total_rev * 100) if total_rev > 0 else 0.0

    # --- Executive Story / Big Idea Banner (Dihitung Dinamis dari Data Aktual) ---
    st.markdown(
        f"""
        <div class="story-banner">
            <h4>💡 Tahap Awal Cerita — Ringkasan Utama (The Big Idea)</h4>
            <p>
                Hanya <strong>{c12_pop_pct:.1f}% pelanggan</strong> (<strong>C1 Traditional Affluents</strong> &amp;
                <strong>C2 Absolute Sultans</strong>) yang menyumbang <strong>{c12_rev_pct:.1f}% total pendapatan
                (${c12_rev:,.0f})</strong>. Sebaliknya, segmen terbesar <strong>C0 Budget-Conscious Browsers</strong>
                ({c0_pop_pct:.1f}% populasi) hanya menghasilkan <strong>{c0_rev_pct:.1f}% pendapatan (${c0_rev:,.0f})</strong>.
                Pertahankan margin segmen VIP melalui layanan eksklusif dan kurangi subsidi promosi massal pada C0.
            </p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    # --- Row 1: Macro KPIs ---
    kpi_cols = st.columns(4)
    avg_income = float(df["Income"].mean()) if "Income" in df.columns else 0.0
    avg_spending = float(df["Total_Spent"].mean()) if "Total_Spent" in df.columns else 0.0

    with kpi_cols[0]:
        st.metric(
            label="Total Pelanggan Valid",
            value=f"{total_customers:,}",
            help="Jumlah pelanggan bersih setelah penghapusan data kosong dan 3 outlier ekstrem",
        )
    with kpi_cols[1]:
        st.metric(
            label="Total Akumulasi Pendapatan",
            value=f"${total_rev:,.0f}",
            delta=f"C1+C2 menyumbang {c12_rev_pct:.1f}%",
            delta_color="off",
        )
    with kpi_cols[2]:
        st.metric(
            label="Rata-rata Pendapatan / Tahun",
            value=f"${avg_income:,.0f}",
        )
    with kpi_cols[3]:
        st.metric(
            label="Rata-rata Pengeluaran Pelanggan",
            value=f"${avg_spending:,.0f}",
        )

    st.markdown("---")

    # --- Interactive Focus Control (Affordances) ---
    focus_options = {
        "Fokus Mesin Profit (C1 & C2)": [1, 2],
        "Tampilkan Semua Segmen": None,
        f"Sorot C0: {CLUSTER_PERSONAS[0]['name']}": [0],
        f"Sorot C1: {CLUSTER_PERSONAS[1]['name']}": [1],
        f"Sorot C2: {CLUSTER_PERSONAS[2]['name']}": [2],
        f"Sorot C3: {CLUSTER_PERSONAS[3]['name']}": [3],
    }
    selected_focus_label = st.radio(
        "Sorot Fokus Segmen pada Grafik:",
        options=list(focus_options.keys()),
        horizontal=True,
        key="dashboard_focus_radio",
    )
    focus_clusters = focus_options[selected_focus_label]

    # --- Row 2: Populasi vs Kontribusi Revenue ---
    dist_cols = st.columns(2)
    with dist_cols[0]:
        st.plotly_chart(
            create_cluster_bar(df, focus_clusters=focus_clusters, theme_mode=theme_mode),
            use_container_width=True,
        )
    with dist_cols[1]:
        st.plotly_chart(
            create_revenue_bar(df, focus_clusters=focus_clusters, theme_mode=theme_mode),
            use_container_width=True,
        )

    # --- Row 3: Value vs Engagement & Product Composition ---
    insight_cols = st.columns(2)
    with insight_cols[0]:
        st.plotly_chart(
            create_value_engagement_scatter(df, focus_clusters=focus_clusters, theme_mode=theme_mode),
            use_container_width=True,
        )
    with insight_cols[1]:
        st.plotly_chart(
            create_product_composition_bar(df, theme_mode=theme_mode),
            use_container_width=True,
        )
