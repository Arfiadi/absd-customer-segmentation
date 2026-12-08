"""
inference.py — Tab 3: Validasi Statistik / Analisis Inferensia (TENGAH CERITA).

Menyajikan bukti inferensia secara visual, ringkas, dan diterjemahkan ke implikasi bisnis:
1. Uji Prasyarat (Shapiro-Wilk & Levene -> justificasi Non-Parametrik)
2. Peringkat Kekuatan Pembeda Kruskal-Wallis (Epsilon-squared) & Temuan Recency
3. Eksplorator Uji Lanjutan Post-Hoc Mann-Whitney U (Holm-Bonferroni)
4. Uji Asosiasi Fitur Kategorik (Chi-Square + Cramér's V) & Catatan Metodologis
"""

import pandas as pd
import streamlit as st

from config.settings import FEATURE_LABELS_ID
from src.statistics import (
    NUMERIC_INFERENTIAL_FEATURES,
    get_assumption_and_kruskal,
    get_categorical_chi2,
    get_posthoc_mannwhitney,
    get_spearman_summary,
)
from src.visualizer import (
    create_effect_size_bar,
    create_feature_comparison_box,
    create_posthoc_matrix,
)


def _fmt_p(p_val: float) -> str:
    if pd.isna(p_val):
        return "—"
    if p_val < 0.001:
        return "< 0,001"
    return f"{p_val:.4f}".replace(".", ",")


def render(df: pd.DataFrame, theme_mode: str = "dark") -> None:
    """Merender konten Tab 3: Validasi Statistik (Analisis Inferensia)."""
    st.markdown(
        """
        <div class="story-banner">
            <h4>🧪 Tahap Tengah Cerita (Bagian 2) — Validasi Statistik &amp; Analisis Inferensia</h4>
            <p>
                Apakah perbedaan antar-keempat segmen benar-benar bermakna secara statistik atau sekadar kebetulan sampel?
                Pengujian prasyarat menunjukkan <strong>14/14 fitur numerik tidak berdistribusi normal</strong> (Shapiro-Wilk
                <em>p</em> &lt; 0,001) dan <strong>13/14 tidak homogen</strong> (Levene <em>p</em> &lt; 0,05), sehingga digunakan
                uji non-parametrik <strong>Kruskal-Wallis</strong>, <strong>Post-Hoc Mann-Whitney U (Holm-Bonferroni)</strong>,
                serta <strong>Chi-Square</strong> untuk variabel kategorik (<em>N</em> = 2.213).
            </p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    kw_df = get_assumption_and_kruskal(df)
    chi_df = get_categorical_chi2(df)
    spearman_df = get_spearman_summary(df)

    # --- Bagian 1: KPI Uji Prasyarat & Validasi ---
    n_num = len(kw_df)
    n_non_normal = int((~kw_df["Normal"]).sum())
    n_sig = int(kw_df["Signifikan"].sum())
    non_sig_row = kw_df[~kw_df["Signifikan"]]
    recency_p = float(non_sig_row["p_value"].iloc[0]) if len(non_sig_row) > 0 else 0.956

    k_cols = st.columns(4)
    with k_cols[0]:
        st.metric("Fitur Gagal Uji Normalitas", f"{n_non_normal}/{n_num}", delta="Dasar pakai Non-Parametrik", delta_color="off")
    with k_cols[1]:
        st.metric("Fitur Berbeda Signifikan", f"{n_sig}/{n_num}", delta="Kruskal-Wallis p < 0,001", delta_color="off")
    with k_cols[2]:
        top_feat = kw_df.iloc[0]
        st.metric(
            "Pembeda Terkuat (Validasi Eksternal)",
            f"ε² = {top_feat['Epsilon_Sq']:.3f}",
            delta=top_feat["Label"],
            delta_color="off",
        )
    with k_cols[3]:
        st.metric(
            "Fitur Tidak Signifikan",
            f"Recency (p = {recency_p:.3f})",
            delta="Risiko pasif merata di semua segmen",
            delta_color="off",
        )

    st.markdown("---")

    # --- Bagian 2: Ranking Effect Size + Sorotan Temuan Bisnis ---
    st.plotly_chart(create_effect_size_bar(kw_df, theme_mode=theme_mode), use_container_width=True)

    col_insight1, col_insight2 = st.columns(2)
    with col_insight1:
        st.markdown(
            """
            <div class="callout-box">
                <strong>🔎 Temuan Kritis — Mengapa <em>Recency</em> Tidak Signifikan (<em>p</em> = 0,956)?</strong><br>
                Rata-rata jeda pembelian terakhir di keempat klaster seragam di kisaran <strong>48,5–49,5 hari</strong>
                (<em>H</em> = 0,32, <em>p</em> = 0,956). Artinya, <strong>pelanggan VIP (C1 &amp; C2) memiliki risiko
                menjadi pasif (<em>dormant</em>) yang sama besarnya dengan pelanggan pasar massal</strong>.
                Retensi berbasis pengingat jeda waktu wajib diterapkan pada C1 dan C2, bukan hanya C0.
            </div>
            """,
            unsafe_allow_html=True,
        )
    with col_insight2:
        rho_web = float(spearman_df.loc[spearman_df["Variabel_X"] == "NumWebVisitsMonth", "Spearman_rho"].iloc[0])
        rho_deals = float(spearman_df.loc[spearman_df["Variabel_X"] == "NumDealsPurchases", "Spearman_rho"].iloc[0])
        p_deals = float(spearman_df.loc[spearman_df["Variabel_X"] == "NumDealsPurchases", "p_value"].iloc[0])
        st.markdown(
            f"""
            <div class="callout-box">
                <strong>📉 Paradoks Kunjungan Web &amp; Diskon (Korelasi Rank Spearman)</strong><br>
                • <strong>Kunjungan Web vs Total Belanja:</strong> ρ = <strong>{rho_web:.3f}</strong> (<em>p</em> &lt; 0,001) —
                kunjungan web yang sering justru berasosiasi dengan belanja lebih rendah (banyak <em>window-shopping</em> di C0).<br>
                • <strong>Transaksi Diskon vs Total Belanja:</strong> ρ = <strong>{rho_deals:.3f}</strong> (<em>p</em> = {p_deals:.3f}, tidak sig.) —
                memperbanyak transaksi diskon tidak berasosiasi dengan kenaikan nilai belanja total.
            </div>
            """,
            unsafe_allow_html=True,
        )

    st.markdown("---")

    # --- Bagian 3: Eksplorator Post-Hoc Pairwise ---
    st.markdown("### 🔬 Eksplorator Uji Lanjutan (Post-Hoc Mann-Whitney U + Holm-Bonferroni)")
    feat_options = {FEATURE_LABELS_ID.get(f, f): f for f in NUMERIC_INFERENTIAL_FEATURES if f in df.columns}
    selected_feat_label = st.selectbox(
        "Pilih fitur numerik untuk memeriksa perbedaan tiap pasangan klaster:",
        options=list(feat_options.keys()),
        index=0,
        key="inference_feature_select",
    )
    selected_feat = feat_options[selected_feat_label]
    posthoc_df = get_posthoc_mannwhitney(df, selected_feat)

    p_cols = st.columns(2)
    with p_cols[0]:
        st.plotly_chart(
            create_posthoc_matrix(posthoc_df, selected_feat_label, theme_mode=theme_mode),
            use_container_width=True,
        )
    with p_cols[1]:
        st.plotly_chart(
            create_feature_comparison_box(df, selected_feat, theme_mode=theme_mode),
            use_container_width=True,
        )

    with st.expander("Lihat Tabel Rincian Uji Prasyarat, Kruskal-Wallis, dan Post-Hoc"):
        kw_display = kw_df[["Label", "Tipe_Validasi", "Shapiro_Min_p", "Levene_p", "Kruskal_H", "p_value", "Epsilon_Sq", "Kategori_Efek"]].copy()
        kw_display["Shapiro_Min_p"] = kw_display["Shapiro_Min_p"].map(_fmt_p)
        kw_display["Levene_p"] = kw_display["Levene_p"].map(_fmt_p)
        kw_display["p_value"] = kw_display["p_value"].map(_fmt_p)
        kw_display["Kruskal_H"] = kw_display["Kruskal_H"].round(2)
        kw_display["Epsilon_Sq"] = kw_display["Epsilon_Sq"].round(3)
        st.dataframe(kw_display, use_container_width=True, hide_index=True)

        ph_display = posthoc_df[["Pasangan", "Median_A", "Median_B", "Selisih_Median", "p_adj_Holm", "Rank_Biserial_r", "Signifikan"]].copy()
        ph_display["p_adj_Holm"] = ph_display["p_adj_Holm"].map(_fmt_p)
        ph_display["Rank_Biserial_r"] = ph_display["Rank_Biserial_r"].round(3)
        st.dataframe(ph_display, use_container_width=True, hide_index=True)

    st.markdown("---")

    # --- Bagian 4: Uji Asosiasi Kategorik & Catatan Epistemik ---
    st.markdown("### 📊 Uji Asosiasi Fitur Kategorik (Chi-Square &amp; Cramér's V)")
    chi_display = chi_df[["Label", "Tipe_Validasi", "Chi2", "df", "p_Efektif", "Cramers_V", "Catatan_Asumsi", "Signifikan"]].copy()
    chi_display["Chi2"] = chi_display["Chi2"].round(2)
    chi_display["p_Efektif"] = chi_display["p_Efektif"].map(_fmt_p)
    chi_display["Cramers_V"] = chi_display["Cramers_V"].round(3)
    chi_display.columns = ["Fitur", "Peran Validasi", "Chi²", "df", "p-value Efektif", "Cramér's V", "Catatan Asumsi", "Signifikan"]
    st.dataframe(chi_display, use_container_width=True, hide_index=True)

    st.info(
        "**Catatan Metodologis (Kejujuran Epistemik):** "
        "Seluruh hasil uji di atas mengindikasikan **asosiasi statistik dan tingkat separabilitas antar-segmen, bukan hubungan sebab-akibat**. "
        "Selain itu, karena label klaster dibentuk dari 21 fitur model (*post-selection inference*), besaran nilai *p* pada fitur pembentuk PCA "
        "berfungsi untuk memeringkat kekuatan pemisahan (ε²), sedangkan fitur di luar input PCA — seperti **Total Pengeluaran**, "
        "**Total Transaksi**, dan **Total Tanggungan Anak** — menjadi tolok ukur validasi eksternal yang lebih objektif."
    )
