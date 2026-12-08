"""
run_inferential_analysis.py — Skrip reproduksibel untuk menghasilkan seluruh
tabel analisis inferensia (CSV + Markdown) dan 5 figur 300-DPI berlatar terang
untuk Laporan UAS dan Slide Presentasi PPT.
"""

import os
import sys
import warnings

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from sklearn.exceptions import InconsistentVersionWarning

warnings.filterwarnings("ignore", category=InconsistentVersionWarning)

ROOT_DIR = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
APP_DIR = os.path.join(ROOT_DIR, "streamlit_app")
sys.path.insert(0, APP_DIR)

from config.settings import CLUSTER_PERSONAS, FEATURE_LABELS_ID, get_theme  # noqa: E402
from src.data_loader import compute_data_cleaning_summary, load_clean_customer_dataframe  # noqa: E402
from src.inference import predict_cluster_batch  # noqa: E402
from src.statistics import (  # noqa: E402
    compute_assumption_and_kruskal,
    compute_categorical_chi2,
    compute_cluster_summary,
    compute_posthoc_mannwhitney,
    compute_spearman_summary,
)

OUT_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "outputs")
FIG_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "figures")
os.makedirs(OUT_DIR, exist_ok=True)
os.makedirs(FIG_DIR, exist_ok=True)

LIGHT_THEME = get_theme("light")
PALETTE = LIGHT_THEME["cluster_colors"]

plt.rcParams.update(
    {
        "font.family": "sans-serif",
        "font.sans-serif": ["DejaVu Sans", "Arial"],
        "axes.edgecolor": "#CBD5E1",
        "axes.linewidth": 0.8,
        "figure.facecolor": "#FFFFFF",
        "axes.facecolor": "#FFFFFF",
        "text.color": "#0F172A",
        "axes.labelcolor": "#334155",
        "xtick.color": "#334155",
        "ytick.color": "#334155",
    }
)


def _clean_ax(ax) -> None:
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)


def generate_fig1_populasi_vs_revenue(cluster_summary: pd.DataFrame) -> str:
    """Figur 1: Perbandingan porsi Populasi vs Kontribusi Revenue antar segmen."""
    df_s = cluster_summary.sort_values("Revenue_Pct", ascending=True).copy()
    labels = [f"C{int(c)}: {CLUSTER_PERSONAS[int(c)]['name']}" for c in df_s["Cluster"]]
    y = np.arange(len(labels))
    bar_h = 0.36

    fig, ax = plt.subplots(figsize=(9.5, 4.6), dpi=300)
    bars_pop = ax.barh(y - bar_h / 2, df_s["Populasi_Pct"], height=bar_h, color="#94A3B8", label="Porsi Populasi (%)")
    rev_colors = [PALETTE[int(c)] if int(c) in (1, 2) else "#CBD5E1" for c in df_s["Cluster"]]
    bars_rev = ax.barh(y + bar_h / 2, df_s["Revenue_Pct"], height=bar_h, color=rev_colors, label="Kontribusi Revenue (%)")

    for b in bars_pop:
        w = b.get_width()
        ax.text(w + 0.8, b.get_y() + b.get_height() / 2, f"{w:.1f}%", va="center", fontsize=9.5, color="#475569")
    for idx, b in enumerate(bars_rev):
        w = b.get_width()
        cid = int(df_s.iloc[idx]["Cluster"])
        fw = "bold" if cid in (1, 2) else "normal"
        col = "#0F172A" if cid in (1, 2) else "#475569"
        ax.text(w + 0.8, b.get_y() + b.get_height() / 2, f"{w:.1f}%", va="center", fontsize=10, fontweight=fw, color=col)

    ax.set_yticks(y)
    ax.set_yticklabels(labels, fontsize=10.5, fontweight="bold")
    ax.set_xlim(0, 56)
    ax.set_xlabel("Persentase (%)", fontsize=10)
    ax.set_title(
        "C1 & C2 Hanya 32,4% Populasi Namun Menyumbang 68,3% Revenue\n(Sementara C0 mencakup 45,9% populasi tetapi hanya menyumbang 7,6% revenue)",
        loc="left",
        fontsize=12.5,
        fontweight="bold",
        pad=28,
    )
    ax.legend(
        loc="lower left",
        bbox_to_anchor=(0.0, 1.01),
        ncol=2,
        frameon=False,
        fontsize=9.5,
    )
    ax.grid(axis="x", linestyle=":", alpha=0.45, color="#CBD5E1")
    _clean_ax(ax)
    fig.tight_layout()
    out_path = os.path.join(FIG_DIR, "fig1_populasi_vs_revenue.png")
    fig.savefig(out_path, dpi=300, bbox_inches="tight")
    plt.close(fig)
    return out_path


def generate_fig2_value_vs_engagement(df: pd.DataFrame) -> str:
    """Figur 2: Scatter Value vs Engagement dengan garis referensi rata-rata global."""
    stats_df = (
        df.groupby("Cluster")
        .agg(Avg_Spent=("Total_Spent", "mean"), Avg_Purch=("Total_Purchases", "mean"), N=("Cluster", "count"))
        .reset_index()
    )
    g_spent = float(df["Total_Spent"].mean())
    g_purch = float(df["Total_Purchases"].mean())

    fig, ax = plt.subplots(figsize=(8.6, 4.8), dpi=300)
    ax.axvline(g_purch, color="#94A3B8", linestyle="--", linewidth=1.2)
    ax.axhline(g_spent, color="#94A3B8", linestyle="--", linewidth=1.2)
    ax.text(g_purch + 0.3, 180, f"Rata-rata Transaksi ({g_purch:.1f}x)", fontsize=8.5, color="#64748B")
    ax.text(1.0, g_spent + 40, f"Rata-rata Belanja (${g_spent:,.0f})", fontsize=8.5, color="#64748B")

    offsets = {0: (0, 15), 1: (-26, 14), 2: (-14, 16), 3: (12, -28)}
    for _, row in stats_df.iterrows():
        cid = int(row["Cluster"])
        ax.scatter(row["Avg_Purch"], row["Avg_Spent"], s=210, color=PALETTE[cid], edgecolors="#FFFFFF", linewidth=2, zorder=4)
        dx, dy = offsets[cid]
        ax.annotate(
            f"C{cid}: {CLUSTER_PERSONAS[cid]['name']}\n({int(row['N']):,} plg | ${row['Avg_Spent']:,.0f})",
            xy=(row["Avg_Purch"], row["Avg_Spent"]),
            xytext=(dx, dy),
            textcoords="offset points",
            fontsize=9.2,
            fontweight="bold" if cid in (1, 2) else "normal",
            ha="center",
            color="#0F172A",
        )

    ax.set_xlim(0, 25)
    ax.set_ylim(0, 1820)
    ax.set_xlabel("Rata-rata Frekuensi Transaksi (x)", fontsize=10.5)
    ax.set_ylabel("Rata-rata Total Pengeluaran ($)", fontsize=10.5)
    ax.set_title(
        "Pemetaan Nilai Pelanggan (Value) vs Keterlibatan Transaksi (Engagement)\n(C1 & C2 unggul di kuadran nilai tinggi dan frekuensi transaksi tinggi)",
        loc="left",
        fontsize=12,
        fontweight="bold",
        pad=12,
    )
    ax.grid(True, linestyle=":", alpha=0.45, color="#CBD5E1")
    _clean_ax(ax)
    fig.tight_layout()
    out_path = os.path.join(FIG_DIR, "fig2_value_vs_engagement.png")
    fig.savefig(out_path, dpi=300, bbox_inches="tight")
    plt.close(fig)
    return out_path


def generate_fig3_effect_size_kruskal(kw_df: pd.DataFrame) -> str:
    """Figur 3: Peringkat Effect Size (epsilon-squared) Kruskal-Wallis."""
    plot_df = kw_df.sort_values("Epsilon_Sq", ascending=True).copy()
    colors = []
    for _, row in plot_df.iterrows():
        if not row["Signifikan"]:
            colors.append("#C2410C")
        elif row["Epsilon_Sq"] >= 0.50:
            colors.append("#0D9488")
        elif row["Epsilon_Sq"] >= 0.14:
            colors.append("#0369A1")
        else:
            colors.append("#94A3B8")

    fig, ax = plt.subplots(figsize=(9.5, 5.4), dpi=300)
    bars = ax.barh(plot_df["Label"], plot_df["Epsilon_Sq"], color=colors, height=0.66)

    for idx, b in enumerate(bars):
        w = b.get_width()
        row = plot_df.iloc[idx]
        if not row["Signifikan"]:
            txt = f"ε² = {w:.3f} — TIDAK SIGNIFIKAN (p = {row['p_value']:.3f})"
            tcol = "#C2410C"
            fw = "bold"
        else:
            txt = f"ε² = {w:.3f} ({row['Kategori_Efek']})"
            tcol = "#0F172A"
            fw = "bold" if row["Epsilon_Sq"] >= 0.50 else "normal"
        ax.text(w + 0.015, b.get_y() + b.get_height() / 2, txt, va="center", fontsize=9, fontweight=fw, color=tcol)

    ax.set_xlim(0, 1.12)
    ax.set_xlabel("Effect Size Kruskal-Wallis (Epsilon-squared, ε²)", fontsize=10)
    ax.set_title(
        "Daya Belanja & Produk Memisahkan Segmen Secara Tajam; Recency Seragam (p = 0,956)\n(Uji Kruskal-Wallis H pada N = 2.213; warna oranye menandai fitur tidak signifikan)",
        loc="left",
        fontsize=12,
        fontweight="bold",
        pad=12,
    )
    ax.grid(axis="x", linestyle=":", alpha=0.45, color="#CBD5E1")
    _clean_ax(ax)
    fig.tight_layout()
    out_path = os.path.join(FIG_DIR, "fig3_effect_size_kruskal.png")
    fig.savefig(out_path, dpi=300, bbox_inches="tight")
    plt.close(fig)
    return out_path


def generate_fig4_income_spent_boxplot(df: pd.DataFrame) -> str:
    """Figur 4: Distribusi Income dan Total_Spent per klaster setelah pembersihan outlier."""
    fig, axes = plt.subplots(1, 2, figsize=(10.5, 4.6), dpi=300)
    clusters = [0, 1, 2, 3]
    short_names = [f"C{c}\n{CLUSTER_PERSONAS[c]['short_name'].split(': ')[1]}" for c in clusters]

    for ax, col, title, ylabel in [
        (axes[0], "Income", "Distribusi Pendapatan Tahunan ($)\n(Bebas outlier ekstrem $666.666)", "Pendapatan ($)"),
        (axes[1], "Total_Spent", "Distribusi Total Pengeluaran ($)\n(Validasi eksternal terkuat, ε² = 0,788)", "Total Pengeluaran ($)"),
    ]:
        data = [df.loc[df["Cluster"] == c, col].to_numpy() for c in clusters]
        bp = ax.boxplot(data, tick_labels=short_names, patch_artist=True, widths=0.55, showfliers=True,
                        flierprops=dict(marker="o", markersize=3, alpha=0.35, markerfacecolor="#64748B", markeredgecolor="none"))
        for patch, cid in zip(bp["boxes"], clusters):
            patch.set_facecolor(PALETTE[cid])
            patch.set_alpha(0.85)
        for med in bp["medians"]:
            med.set_color("#0F172A")
            med.set_linewidth(2)
        ax.set_title(title, loc="left", fontsize=11, fontweight="bold", pad=10)
        ax.set_ylabel(ylabel, fontsize=10)
        ax.grid(axis="y", linestyle=":", alpha=0.45, color="#CBD5E1")
        _clean_ax(ax)

    fig.tight_layout()
    out_path = os.path.join(FIG_DIR, "fig4_income_spent_boxplot.png")
    fig.savefig(out_path, dpi=300, bbox_inches="tight")
    plt.close(fig)
    return out_path


def generate_fig5_spearman_paradox(df: pd.DataFrame, spearman_df: pd.DataFrame) -> str:
    """Figur 5: Visualisasi paradoks Kunjungan Web & Transaksi Diskon terhadap Total Pengeluaran."""
    fig, axes = plt.subplots(1, 2, figsize=(10.5, 4.5), dpi=300)
    rng = np.random.default_rng(42)

    rho_web = float(spearman_df.loc[spearman_df["Variabel_X"] == "NumWebVisitsMonth", "Spearman_rho"].iloc[0])
    rho_deals = float(spearman_df.loc[spearman_df["Variabel_X"] == "NumDealsPurchases", "Spearman_rho"].iloc[0])
    p_deals = float(spearman_df.loc[spearman_df["Variabel_X"] == "NumDealsPurchases", "p_value"].iloc[0])

    for ax, col_x, xlabel, title in [
        (
            axes[0],
            "NumWebVisitsMonth",
            "Kunjungan Website / Bulan",
            f"Kunjungan Web Tinggi ≠ Belanja Besar\n(Spearman ρ = {rho_web:.3f}, p < 0,001)",
        ),
        (
            axes[1],
            "NumDealsPurchases",
            "Jumlah Transaksi Diskon / Deals",
            f"Intensitas Diskon Tidak Naikkan Belanja\n(Spearman ρ = {rho_deals:.3f}, p = {p_deals:.3f} [Tidak Sig.])",
        ),
    ]:
        for cid in [0, 3, 1, 2]:
            sub = df[df["Cluster"] == cid]
            jitter = rng.uniform(-0.22, 0.22, size=len(sub))
            ax.scatter(
                sub[col_x] + jitter,
                sub["Total_Spent"],
                s=14,
                alpha=0.45,
                color=PALETTE[cid],
                label=CLUSTER_PERSONAS[cid]["short_name"],
                edgecolors="none",
            )
        ax.set_xlabel(xlabel, fontsize=10)
        ax.set_ylabel("Total Pengeluaran ($)", fontsize=10)
        ax.set_title(title, loc="left", fontsize=11, fontweight="bold", pad=10)
        ax.grid(True, linestyle=":", alpha=0.4, color="#CBD5E1")
        _clean_ax(ax)

    axes[1].legend(loc="upper right", frameon=True, facecolor="#F8FAFC", edgecolor="#CBD5E1", fontsize=8.5, markerscale=1.6)
    fig.tight_layout()
    out_path = os.path.join(FIG_DIR, "fig5_spearman_paradox.png")
    fig.savefig(out_path, dpi=300, bbox_inches="tight")
    plt.close(fig)
    return out_path


def main() -> None:
    clean_meta = compute_data_cleaning_summary()
    df = load_clean_customer_dataframe()
    df["Cluster"] = predict_cluster_batch(df)

    cluster_summary = compute_cluster_summary(df)
    kw_df = compute_assumption_and_kruskal(df)
    chi_df = compute_categorical_chi2(df)
    spearman_df = compute_spearman_summary(df)

    key_posthoc_features = [
        "Total_Spent", "Income", "Total_Purchases", "NumDealsPurchases", "NumWebVisitsMonth", "Recency"
    ]
    posthoc_frames = []
    for feat in key_posthoc_features:
        ph = compute_posthoc_mannwhitney(df, feat)
        ph.insert(0, "Fitur", feat)
        ph.insert(1, "Label", FEATURE_LABELS_ID.get(feat, feat))
        posthoc_frames.append(ph)
    posthoc_all = pd.concat(posthoc_frames, ignore_index=True)

    # Ekspor CSV
    cluster_summary.to_csv(os.path.join(OUT_DIR, "cluster_summary.csv"), index=False)
    kw_df.to_csv(os.path.join(OUT_DIR, "kruskal_wallis_summary.csv"), index=False)
    posthoc_all.to_csv(os.path.join(OUT_DIR, "posthoc_pairwise_summary.csv"), index=False)
    chi_df.to_csv(os.path.join(OUT_DIR, "chi_square_summary.csv"), index=False)
    spearman_df.to_csv(os.path.join(OUT_DIR, "spearman_summary.csv"), index=False)

    # Ekspor ringkasan Markdown
    md_path = os.path.join(OUT_DIR, "inferential_report_tables.md")
    with open(md_path, "w", encoding="utf-8") as f:
        f.write("# Ringkasan Output Analisis Inferensia (N = {:,})\n\n".format(len(df)))
        f.write(f"- Data mentah: `{clean_meta['raw_rows']}`, missing: `{clean_meta['missing_rows']}`, outlier dihapus: `{clean_meta['removed_outliers']}`, valid: `{clean_meta['clean_rows']}`\n\n")
        f.write("## 1. Ringkasan Segmen\n\n")
        f.write(cluster_summary.to_markdown(index=False) + "\n\n")
        f.write("## 2. Uji Prasyarat & Kruskal-Wallis\n\n")
        f.write(kw_df.to_markdown(index=False) + "\n\n")
        f.write("## 3. Uji Chi-Square Kategorik\n\n")
        f.write(chi_df.to_markdown(index=False) + "\n\n")
        f.write("## 4. Korelasi Rank Spearman\n\n")
        f.write(spearman_df.to_markdown(index=False) + "\n\n")
        f.write("## 5. Post-Hoc Mann-Whitney U (Holm-Bonferroni) — 6 Fitur Utama\n\n")
        f.write(posthoc_all.to_markdown(index=False) + "\n")

    # Hasilkan 5 gambar PNG 300-DPI
    figs = [
        generate_fig1_populasi_vs_revenue(cluster_summary),
        generate_fig2_value_vs_engagement(df),
        generate_fig3_effect_size_kruskal(kw_df),
        generate_fig4_income_spent_boxplot(df),
        generate_fig5_spearman_paradox(df, spearman_df),
    ]

    print(f"Selesai! Clean rows = {len(df)}")
    print("CSV/MD exported to:", OUT_DIR)
    for p in figs:
        print("Figure saved:", p)


if __name__ == "__main__":
    main()
