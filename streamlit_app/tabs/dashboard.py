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
            border-left: 4px solid #6C63FF;
            border-radius: 6px;
            padding: 10px 16px;
            margin-bottom: 12px;
        ">
            <h4 style="margin: 0 0 4px 0; color: #FAFAFA; font-size: 0.95em; display: flex; align-items: center; gap: 6px;">
                💡 <span>Executive Takeaway (Big Idea)</span>
            </h4>
            <p style="margin: 0; color: #DDDDDD; font-size: 0.88em; line-height: 1.5;">
                <strong>Cluster 2 (Absolute Sultans)</strong> & <strong>Cluster 1 (Traditional Affluents)</strong> menguasai <strong>>80% revenue</strong> meski populasinya &lt;50%. Alihkan anggaran promosi diskon massal ke program retensi VIP dan optimasi toko fisik untuk mengamankan profit engine utama.
            </p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    # --- Row 1: Macro KPIs ---
    st.markdown("<h4 style='margin:0 0 6px 0; font-size:1.05em; color:#FAFAFA;'>📈 Key Performance Indicators</h4>", unsafe_allow_html=True)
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

    st.markdown("<div style='margin: 8px 0 10px 0; border-top: 1px solid rgba(255,255,255,0.08);'></div>", unsafe_allow_html=True)

    # --- Row 2: Customer Distribution and Revenue Contribution ---
    st.markdown("<h4 style='margin:0 0 4px 0; font-size:1.05em; color:#FAFAFA;'>🎯 Ringkasan Segmen & Kontribusi Bisnis</h4>", unsafe_allow_html=True)
    dist_cols = st.columns(2)

    with dist_cols[0]:
        st.plotly_chart(create_cluster_bar(df), use_container_width=True)

    with dist_cols[1]:
        st.plotly_chart(create_revenue_bar(df), use_container_width=True)

    st.markdown("<div style='margin: 8px 0 10px 0; border-top: 1px solid rgba(255,255,255,0.08);'></div>", unsafe_allow_html=True)

    # --- Row 3: Segment Business Insights ---
    st.markdown("<h4 style='margin:0 0 4px 0; font-size:1.05em; color:#FAFAFA;'>📊 Segment Business Insights</h4>", unsafe_allow_html=True)
    insight_cols = st.columns(2)

    with insight_cols[0]:
        st.plotly_chart(create_value_engagement_scatter(df), use_container_width=True)

    with insight_cols[1]:
        st.plotly_chart(create_product_composition_bar(df), use_container_width=True)

