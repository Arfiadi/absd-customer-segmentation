"""
recommendations.py — Tab 3: Rekomendasi Strategis (AKHIR CERITA — PETA AKSI).

Menyajikan rencana aksi bisnis berbasis profil segmen dan temuan inferensia,
termasuk mitigasi dormancy pada C1/C2 (implikasi Recency p = 0,956), pilar manajemen,
dan matriks prioritas alokasi anggaran.
"""

import pandas as pd
import streamlit as st

from config.settings import CLUSTER_PERSONAS, get_cluster_color


def _render_strategy_card(
    df: pd.DataFrame,
    cluster_id: int,
    theme_mode: str,
    expanded: bool = False,
) -> None:
    """Merender kartu strategi lengkap untuk satu cluster dalam Bahasa Indonesia konsisten."""
    persona = CLUSTER_PERSONAS[cluster_id]
    c_color = get_cluster_color(cluster_id, theme_mode)

    cluster_count = int((df["Cluster"] == cluster_id).sum())
    total_count = len(df) or 1
    cluster_pct = (cluster_count / total_count) * 100
    rev_cluster = float(df.loc[df["Cluster"] == cluster_id, "Total_Spent"].sum())
    total_rev = float(df["Total_Spent"].sum()) or 1.0
    rev_pct = (rev_cluster / total_rev) * 100

    expander_title = (
        f"{persona['emoji']} Cluster {cluster_id}: {persona['name']} | "
        f"{cluster_count:,} pelanggan ({cluster_pct:.1f}% populasi) · {rev_pct:.1f}% revenue"
    )

    with st.expander(expander_title, expanded=expanded):
        strat_cols = st.columns(3)
        with strat_cols[0]:
            st.markdown(f"<h4 style='color:{c_color};'>🎯 Strategi Pemasaran</h4>", unsafe_allow_html=True)
            for item in persona["marketing_playbook"]:
                st.markdown(f"- {item}")

        with strat_cols[1]:
            st.markdown(f"<h4 style='color:{c_color};'>🔒 Strategi Retensi</h4>", unsafe_allow_html=True)
            for item in persona["retention_strategies"]:
                st.markdown(f"- {item}")

        with strat_cols[2]:
            st.markdown(f"<h4 style='color:{c_color};'>📡 Pendekatan Omnichannel</h4>", unsafe_allow_html=True)
            for item in persona["omnichannel"]:
                st.markdown(f"- {item}")


def render(df: pd.DataFrame, theme_mode: str = "dark") -> None:
    """Merender konten Tab 3: Rekomendasi Strategis."""
    st.caption(
        "Matriks prioritas alokasi fokus dan panduan taktis pemasaran, retensi, serta omnichannel untuk tiap segmen."
    )

    st.markdown("### 📊 Matriks Prioritas Alokasi Fokus &amp; Indikator Keberhasilan")
    matrix_df = pd.DataFrame(
        [
            {
                "Segmen": "C2: Absolute Sultans",
                "Prioritas": "Sangat Tinggi (Margin)",
                "Porsi Revenue": "27,2%",
                "Kanal Utama": "Katalog Eksklusif & Concierge VIP",
                "Aksi Kunci": "Early access, paket Wine/Daging premium, pencegahan pasif (Recency > 45 hr)",
                "KPI Target": "Retensi VIP & rata-rata margin/transaksi",
            },
            {
                "Segmen": "C1: Traditional Affluents",
                "Prioritas": "Sangat Tinggi (Volume Bernilai)",
                "Porsi Revenue": "41,0%",
                "Kanal Utama": "Toko Fisik & Katalog",
                "Aksi Kunci": "Layanan personal in-store, event komunitas, pengingat belanja berkala",
                "KPI Target": "Frekuensi kunjungan toko & repeat purchase",
            },
            {
                "Segmen": "C3: Smart Veterans",
                "Prioritas": "Menengah (Perputaran Stok)",
                "Porsi Revenue": "24,1%",
                "Kanal Utama": "Website & Notifikasi Promo",
                "Aksi Kunci": "Kupon terarah, bundling keluarga, program poin loyalitas",
                "KPI Target": "Rasio konversi promo & perputaran stok",
            },
            {
                "Segmen": "C0: Budget-Conscious Browsers",
                "Prioritas": "Efisiensi Biaya",
                "Porsi Revenue": "7,6%",
                "Kanal Utama": "Email Otomatis & Push Low-Cost",
                "Aksi Kunci": "Kurangi iklan berbayar; dorong transaksi pertama produk esensial",
                "KPI Target": "Penurunan CAC & konversi pembelian awal",
            },
        ]
    )
    rows_html = ""
    for row in matrix_df.to_dict(orient="records"):
        rows_html += (
            "<tr>"
            f"<td><strong>{row['Segmen']}</strong></td>"
            f"<td>{row['Prioritas']}</td>"
            f"<td><strong>{row['Porsi Revenue']}</strong></td>"
            f"<td>{row['Kanal Utama']}</td>"
            f"<td>{row['Aksi Kunci']}</td>"
            f"<td>{row['KPI Target']}</td>"
            "</tr>"
        )
    st.markdown(
        f"""
        <table class="priority-table">
            <thead>
                <tr>
                    <th>Segmen</th>
                    <th>Prioritas</th>
                    <th>Porsi Revenue</th>
                    <th>Kanal Utama</th>
                    <th>Aksi Kunci</th>
                    <th>KPI Target</th>
                </tr>
            </thead>
            <tbody>{rows_html}</tbody>
        </table>
        """,
        unsafe_allow_html=True,
    )

    st.markdown("---")
    st.markdown("### 📋 Panduan Playbook Rinci per Segmen")
    for cluster_id in [2, 1, 3, 0]:
        _render_strategy_card(df, cluster_id, theme_mode=theme_mode, expanded=(cluster_id == 2))
