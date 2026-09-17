"""
dashboard.py — Tab 1: Executive Dashboard.

Menampilkan Executive Summary (Big Idea), KPI makro, ringkasan distribusi,
kontribusi revenue, dan insight relasi segmen berbasis Storytelling with Data.
"""

import pandas as pd
import streamlit as st

from config.settings import CLUSTER_PERSONAS
from src.visualizer import (
    create_cluster_bar,
    create_revenue_bar,
    create_value_engagement_scatter,
    create_product_composition_bar,
)


def render(df: pd.DataFrame) -> None:
    """
    Merender konten Tab 1: Executive Dashboard.

    Args:
        df: DataFrame pelanggan lengkap dengan kolom 'Cluster'.
    """
    # --- Executive Story / Big Idea Banner (Storytelling with Data Bab 1) ---
    st.markdown(
        """
        <div style="
            background: linear-gradient(135deg, rgba(108,99,255,0.15), rgba(78,205,196,0.1));
            border-left: 5px solid #6C63FF;
            border-radius: 8px;
            padding: 16px 20px;
            margin-bottom: 24px;
        ">
            <h4 style="margin: 0 0 6px 0; color: #FAFAFA; display: flex; align-items: center; gap: 8px;">
                💡 <span>Executive Takeaway (Big Idea)</span>
            </h4>
            <p style="margin: 0; color: #DDDDDD; font-size: 0.95em; line-height: 1.6;">
                <strong>Cluster 2 (Absolute Sultans)</strong> dan <strong>Cluster 1 (Traditional Affluents)</strong> menguasai <strong>>80% total revenue</strong> perusahaan meskipun populasinya di bawah 50%. Strategi pemasaran harus beralih dari promosi massal diskon ke program retensi VIP dan optimasi toko fisik untuk mengamankan profit engine utama.
            </p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    # --- Row 1: Macro KPIs ---
    st.markdown("### 📈 Key Performance Indicators")
    kpi_cols = st.columns(4)

    total_customers = len(df)
    dominant_cluster = int(df["Cluster"].mode().iloc[0])
    dominant_persona = CLUSTER_PERSONAS[dominant_cluster]

    avg_income = df["Income"].mean() if "Income" in df.columns else 0
    avg_spending = df["Total_Spent"].mean() if "Total_Spent" in df.columns else 0

    with kpi_cols[0]:
        st.metric(
            label="Total Pelanggan",
            value=f"{total_customers:,}",
            help="Jumlah total pelanggan dalam dataset",
        )
    with kpi_cols[1]:
        st.metric(
            label="Segmen Dominan",
            value=f"{dominant_persona['emoji']} C{dominant_cluster}",
            delta=dominant_persona["name"],
            delta_color="off",
            help="Cluster dengan jumlah pelanggan terbanyak",
        )
    with kpi_cols[2]:
        st.metric(
            label="Rata-rata Pendapatan",
            value=f"${avg_income:,.0f}",
            help="Pendapatan rata-rata seluruh pelanggan",
        )
    with kpi_cols[3]:
        st.metric(
            label="Rata-rata Pengeluaran",
            value=f"${avg_spending:,.0f}",
            help="Total pengeluaran rata-rata seluruh pelanggan",
        )

    st.divider()

    # --- Row 2: Customer Distribution and Revenue Contribution ---
    st.markdown("### 🎯 Ringkasan Segmen & Kontribusi Bisnis")
    dist_cols = st.columns(2)

    with dist_cols[0]:
        st.plotly_chart(create_cluster_bar(df), use_container_width=True)

    with dist_cols[1]:
        st.plotly_chart(create_revenue_bar(df), use_container_width=True)

    st.divider()

    # --- Row 3: Segment Business Insights ---
    st.markdown("### 📊 Segment Business Insights")
    insight_cols = st.columns(2)

    with insight_cols[0]:
        st.plotly_chart(create_value_engagement_scatter(df), use_container_width=True)

    with insight_cols[1]:
        st.plotly_chart(create_product_composition_bar(df), use_container_width=True)

