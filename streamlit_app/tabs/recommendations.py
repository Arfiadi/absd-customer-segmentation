"""
recommendations.py — Tab 4: Rekomendasi Strategis (AKHIR CERITA — PETA AKSI).

Menyajikan rencana aksi bisnis berbasis profil segmen dan temuan inferensia,
termasuk mitigasi dormancy pada C1/C2 (implikasi Recency p = 0,956), pilar manajemen,
dan matriks prioritas alokasi anggaran.
"""

import pandas as pd
import streamlit as st

from config.settings import CLUSTER_PERSONAS, get_cluster_color, get_theme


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
        st.markdown(
            f"""
            <div class="callout-box" style="border-left-color: {c_color}; margin-top:4px;">
                {persona['description']}
            </div>
            """,
            unsafe_allow_html=True,
        )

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
    """Merender konten Tab 4: Rekomendasi Strategis."""
    theme = get_theme(theme_mode)

    st.markdown(
        """
        <div class="story-banner">
            <h4>🚀 Tahap Akhir Cerita — Peta Aksi Strategis Berbasis Bukti</h4>
            <p>
                Berbekal temuan kontribusi pendapatan (Tab 1), profil perilaku (Tab 2), dan validasi inferensia
                bahwa <strong>jeda belanja (<em>Recency</em> ~49 hari) seragam di semua segmen</strong> (Tab 3),
                fokus alokasi anggaran pemasaran disusun ke dalam tiga pilar prioritas di bawah ini.
            </p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    # --- 3 Pilar Eksekutif (Kartu Responsif tanpa fixed height clipping) ---
    st.markdown("### 💡 Tiga Pilar Keputusan Manajemen")
    takeaway_cols = st.columns(3)

    c1_col = get_cluster_color(1, theme_mode)
    c2_col = get_cluster_color(2, theme_mode)
    c3_col = get_cluster_color(3, theme_mode)
    c0_col = get_cluster_color(0, theme_mode)

    with takeaway_cols[0]:
        st.markdown(
            f"""
            <div class="strategy-card" style="border-top: 3px solid {c2_col};">
                <h4 style="color:{c2_col};">💰 1. Lindungi Mesin Profit (C1 &amp; C2)</h4>
                <p>
                    <strong>C1 (41,0% revenue)</strong> dan <strong>C2 (27,2% revenue)</strong> menyumbang 68,3% total pendapatan.
                    Fokus pada eksklusivitas, layanan toko fisik, serta <strong>pemicu re-engagement proaktif saat
                    <em>Recency</em> melewati 45 hari</strong> tanpa menggerus margin lewat diskon umum.
                </p>
            </div>
            """,
            unsafe_allow_html=True,
        )

    with takeaway_cols[1]:
        st.markdown(
            f"""
            <div class="strategy-card" style="border-top: 3px solid {c3_col};">
                <h4 style="color:{c3_col};">📦 2. Optimalkan Volume &amp; Stok (C3)</h4>
                <p>
                    <strong>C3 Smart Veterans</strong> menyumbang 24,1% pendapatan dengan frekuensi diskon tertinggi (4,34x).
                    Arahkan kupon terkurasi untuk produk berputar cepat dan paket kebutuhan rumah tangga agar
                    perputaran inventaris terjaga tanpa menyubsidi segmen atas.
                </p>
            </div>
            """,
            unsafe_allow_html=True,
        )

    with takeaway_cols[2]:
        st.markdown(
            f"""
            <div class="strategy-card" style="border-top: 3px solid {c0_col};">
                <h4 style="color:{c0_col};">📉 3. Efisiensi Biaya Akuisisi (C0)</h4>
                <p>
                    Korelasi kunjungan web vs belanja bernilai negatif (ρ = −0,476) dipicu tingginya <em>window-shopping</em>
                    di <strong>C0 (45,9% populasi, hanya 7,6% revenue)</strong>. Pangkas iklan berbayar mahal; gunakan
                    otomatisasi email berbiaya rendah dan penawaran produk esensial ekonomis.
                </p>
            </div>
            """,
            unsafe_allow_html=True,
        )

    st.markdown("---")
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
