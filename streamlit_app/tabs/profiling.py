"""
profiling.py — Tab 2: Profil & Perilaku Segmen (TENGAH CERITA — EKSPLORASI).

Membedah karakteristik tiap segmen melalui heatmap makro berlabel manusiawi,
kartu persona, perbandingan metrik perilaku & produk, serta sebaran demografis
yang bebas dari distorsi outlier ekstrem.
"""

import pandas as pd
import streamlit as st

from config.settings import CLUSTER_PERSONAS, get_cluster_color
from src.visualizer import (
    create_age_distribution,
    create_behavioral_bar,
    create_cluster_heatmap,
    create_education_bar,
    create_income_boxplot,
    create_spending_breakdown,
)


def _render_persona_card(cluster_id: int, df: pd.DataFrame, theme_mode: str) -> None:
    """Merender kartu informasi persona klaster terpilih."""
    persona = CLUSTER_PERSONAS[cluster_id]
    c_color = get_cluster_color(cluster_id, theme_mode)
    cluster_data = df[df["Cluster"] == cluster_id]
    n_customers = len(cluster_data)
    pct = (n_customers / len(df)) * 100 if len(df) > 0 else 0.0

    st.markdown(
        f"""
        <div class="callout-box" style="border-left-color: {c_color};">
            <h3 style="margin:0 0 4px 0; color:{c_color};">
                {persona['emoji']} Cluster {cluster_id}: {persona['name']}
            </h3>
            <p style="margin:0 0 8px 0; font-size:0.9rem; opacity:0.85;">
                {persona['subtitle']} &middot; <strong>{n_customers:,} pelanggan</strong> ({pct:.1f}% populasi)
            </p>
            <p style="margin:0; line-height:1.6;">
                {persona['description']}
            </p>
        </div>
        """,
        unsafe_allow_html=True,
    )


def _render_key_stats(cluster_id: int, df: pd.DataFrame) -> None:
    """Merender 4 metrik perbandingan segmen vs rata-rata seluruh populasi."""
    cluster_data = df[df["Cluster"] == cluster_id]
    global_mean = df.select_dtypes(include="number").mean()
    cluster_mean = cluster_data.select_dtypes(include="number").mean()
    cluster_median = cluster_data.select_dtypes(include="number").median()

    stat_cols = st.columns(4)
    stats = [
        ("Rata-rata Pendapatan", "Income", "${:,.0f}"),
        ("Rata-rata Pengeluaran", "Total_Spent", "${:,.0f}"),
        ("Rata-rata Usia", "Age", "{:.0f} thn"),
        ("Jeda Belanja Terakhir", "Recency", "{:.1f} hari"),
    ]

    for col, (label, feature, fmt) in zip(stat_cols, stats):
        if feature in cluster_mean.index:
            val = float(cluster_mean[feature])
            med_val = float(cluster_median[feature])
            glob = float(global_mean[feature])
            delta = val - glob
            sign = "+" if delta >= 0 else "-"
            delta_str = f"{sign}{fmt.format(abs(delta))} vs global"
            d_color = "off" if feature in {"Age", "Recency"} else "normal"
            with col:
                st.metric(
                    label=label,
                    value=fmt.format(val),
                    delta=delta_str,
                    delta_color=d_color,
                    help=f"Median segmen: {fmt.format(med_val)} | Rata-rata global: {fmt.format(glob)}",
                )


def render(df: pd.DataFrame, theme_mode: str = "dark") -> None:
    """Merender konten Tab 2: Profil & Perilaku Segmen."""
    st.markdown(
        """
        <div class="story-banner">
            <h4>🔍 Tahap Tengah Cerita (Bagian 1) — Membedah DNA Tiap Segmen</h4>
            <p>
                Setelah melihat kesenjangan kontribusi pendapatan pada ringkasan awal, peta heatmap dan profil
                interaktif di bawah ini menjelaskan <strong>mengapa</strong> perilaku belanja, saluran pilihan, dan
                profil demografis setiap segmen berbeda.
            </p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.plotly_chart(create_cluster_heatmap(df, theme_mode=theme_mode), use_container_width=True)

    st.markdown("---")
    st.markdown("### Pilih Segmen untuk Analisis Mendalam")

    cluster_options = {
        f"{CLUSTER_PERSONAS[i]['emoji']} Cluster {i}: {CLUSTER_PERSONAS[i]['name']}": i
        for i in sorted(df["Cluster"].unique())
    }
    selected_label = st.radio(
        "Pilih Segmen",
        options=list(cluster_options.keys()),
        horizontal=True,
        label_visibility="collapsed",
        key="profiling_cluster_radio",
    )
    selected_id = cluster_options[selected_label]

    _render_persona_card(selected_id, df, theme_mode=theme_mode)
    _render_key_stats(selected_id, df)

    st.markdown("---")
    chart_cols = st.columns(2)
    with chart_cols[0]:
        st.plotly_chart(create_behavioral_bar(df, selected_id, theme_mode=theme_mode), use_container_width=True)
    with chart_cols[1]:
        st.plotly_chart(create_spending_breakdown(df, selected_id, theme_mode=theme_mode), use_container_width=True)

    demo_cols = st.columns(2)
    with demo_cols[0]:
        st.plotly_chart(create_age_distribution(df, selected_id, theme_mode=theme_mode), use_container_width=True)
    with demo_cols[1]:
        st.plotly_chart(create_education_bar(df, selected_id, theme_mode=theme_mode), use_container_width=True)

    st.plotly_chart(
        create_income_boxplot(df, selected_cluster=selected_id, theme_mode=theme_mode),
        use_container_width=True,
    )
