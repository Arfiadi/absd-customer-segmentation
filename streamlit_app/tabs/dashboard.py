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

    # --- Row 1: 4 Structured KPIs (Lagging, Ratio, Leading Risk, Counter-Metric) ---
    vip_df = df[c12_mask]
    c0_df = df[c0_mask]
    c3_df = df[df["Cluster"] == 3]

    vip_n = len(vip_df)
    vip_avg_spent = float(vip_df["Total_Spent"].mean()) if vip_n > 0 else 0.0
    c0_avg_spent = float(c0_df["Total_Spent"].mean()) if len(c0_df) > 0 else 1.0
    value_ratio = (vip_avg_spent / c0_avg_spent) if c0_avg_spent > 0 else 0.0
    global_med_spent = float(df["Total_Spent"].median()) if "Total_Spent" in df.columns else 0.0

    vip_dormant_n = int((vip_df["Recency"] > 45).sum()) if ("Recency" in vip_df.columns and vip_n > 0) else 0
    vip_dormant_pct = (vip_dormant_n / vip_n * 100) if vip_n > 0 else 0.0

    vip_purch_sum = float(vip_df["Total_Purchases"].sum()) if "Total_Purchases" in vip_df.columns else 0.0
    vip_deals_pct = (
        float(vip_df["NumDealsPurchases"].sum()) / vip_purch_sum * 100
        if ("NumDealsPurchases" in vip_df.columns and vip_purch_sum > 0)
        else 0.0
    )
    c3_purch_sum = float(c3_df["Total_Purchases"].sum()) if "Total_Purchases" in c3_df.columns else 0.0
    c3_deals_pct = (
        float(c3_df["NumDealsPurchases"].sum()) / c3_purch_sum * 100
        if ("NumDealsPurchases" in c3_df.columns and c3_purch_sum > 0)
        else 0.0
    )

    kpi_cols = st.columns(4)
    with kpi_cols[0]:
        st.metric(
            label="Kontribusi Mesin Profit (C1 & C2)",
            value=f"{c12_rev_pct:.1f}%",
            delta=f"${c12_rev:,.0f} dari {c12_pop_pct:.1f}% plg ({vip_n:,}/{total_customers:,})",
            delta_color="off",
            help=(
                "Lagging KPI: Proporsi total pendapatan yang dihasilkan segmen C1 & C2 "
                f"dari keseluruhan N={total_customers:,} pelanggan valid (${total_rev:,.0f})."
            ),
        )
    with kpi_cols[1]:
        st.metric(
            label="Rasio Belanja VIP vs C0",
            value=f"{value_ratio:.1f}×",
            delta=f"VIP ${vip_avg_spent:,.0f} vs C0 ${c0_avg_spent:,.0f} (Med. ${global_med_spent:,.0f})",
            delta_color="off",
            help=(
                "Actionable Ratio: Perbandingan rata-rata belanja segmen VIP (C1+C2) terhadap "
                "segmen mass-market (C0). Median global ditampilkan karena distribusi belanja miring (skewed)."
            ),
        )
    with kpi_cols[2]:
        st.metric(
            label="Risiko VIP Pasif (Recency > 45 hr)",
            value=f"{vip_dormant_pct:.1f}%",
            delta=f"{vip_dormant_n:,} dari {vip_n:,} VIP perlu re-engagement",
            delta_color="off",
            help=(
                "Leading KPI: Persentase pelanggan VIP (C1+C2) yang belum bertransaksi lebih dari 45 hari — "
                "indikator dini untuk memicu kampanye retensi proaktif."
            ),
        )
    with kpi_cols[3]:
        st.metric(
            label="Rasio Diskon VIP (Counter-Metric)",
            value=f"{vip_deals_pct:.1f}%",
            delta=f"Jauh di bawah C3 ({c3_deals_pct:.1f}%) — margin terjaga",
            delta_color="off",
            help=(
                "Counter-Metric (Goodhart's Law): Rasio transaksi diskon terhadap total transaksi pada segmen VIP "
                "(C1+C2) untuk menjaga agar promosi tidak menggerus margin."
            ),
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
