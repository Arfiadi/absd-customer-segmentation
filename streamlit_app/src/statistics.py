"""
statistics.py — Modul analisis inferensia statistik non-parametrik dan kategorik.

Menyediakan fungsi komputasi murni (compute_*) yang dapat digunakan oleh skrip
laporan/ekspor secara mandiri tanpa konteks Streamlit, serta wrapper ter-cache
(@st.cache_data) untuk aplikasi dashboard.
"""

from itertools import combinations
from typing import Dict, List, Tuple

import numpy as np
import pandas as pd
import streamlit as st
from scipy import stats

from config.settings import FEATURE_LABELS_ID

NUMERIC_INFERENTIAL_FEATURES: List[str] = [
    "Total_Spent",
    "MntMeatProducts",
    "Total_Purchases",
    "NumCatalogPurchases",
    "MntWines",
    "Income",
    "NumStorePurchases",
    "NumWebPurchases",
    "NumWebVisitsMonth",
    "NumDealsPurchases",
    "Total_Promos",
    "Age",
    "Customer_Tenure",
    "Recency",
]

CATEGORICAL_INFERENTIAL_FEATURES: List[str] = [
    "Total_Children",
    "Education",
    "Living_With",
    "Complain",
]

EXTERNAL_VALIDATION_FEATURES = {"Total_Spent", "Total_Purchases", "Total_Children"}


def _classify_epsilon_squared(eps2: float, p_val: float) -> str:
    """Mengklasifikasikan besar efek Kruskal-Wallis berdasarkan epsilon-squared."""
    if p_val >= 0.05:
        return "Tidak Signifikan"
    if eps2 >= 0.50:
        return "Sangat Besar"
    if eps2 >= 0.14:
        return "Besar"
    if eps2 >= 0.06:
        return "Sedang"
    return "Kecil"


def _holm_bonferroni(p_values: List[float]) -> List[float]:
    """Menerapkan koreksi multi-perbandingan Holm-Bonferroni."""
    m = len(p_values)
    if m == 0:
        return []
    indexed = sorted(enumerate(p_values), key=lambda x: x[1])
    adjusted = [0.0] * m
    running_max = 0.0
    for rank, (orig_idx, p_val) in enumerate(indexed):
        adj = min(1.0, (m - rank) * p_val)
        running_max = max(running_max, adj)
        adjusted[orig_idx] = running_max
    return adjusted


def _monte_carlo_chi2_p(ct: pd.DataFrame, observed_chi2: float, n_sim: int = 10000, seed: int = 42) -> float:
    """Menghitung p-value simulasi Monte Carlo untuk tabel kontingensi dengan sel expected < 5."""
    rng = np.random.default_rng(seed)
    row_totals = ct.sum(axis=1).to_numpy(dtype=int)
    col_probs = ct.sum(axis=0).to_numpy(dtype=float) / ct.to_numpy().sum()
    n_rows, n_cols = ct.shape
    total_n = int(row_totals.sum())

    expected = np.outer(row_totals, col_probs)
    exceed_count = 0

    for _ in range(n_sim):
        sim_table = np.zeros((n_rows, n_cols), dtype=float)
        for r_idx, r_sum in enumerate(row_totals):
            sim_table[r_idx] = rng.multinomial(r_sum, col_probs)
        with np.errstate(divide="ignore", invalid="ignore"):
            chi2_sim = np.nansum((sim_table - expected) ** 2 / np.where(expected > 0, expected, 1.0))
        if chi2_sim >= observed_chi2 - 1e-12:
            exceed_count += 1

    return (exceed_count + 1) / (n_sim + 1) if total_n > 0 else 1.0


def compute_assumption_and_kruskal(df: pd.DataFrame) -> pd.DataFrame:
    """
    Menjalankan uji prasyarat (Shapiro-Wilk per klaster & Levene) serta
    uji Kruskal-Wallis H-test + effect size epsilon-squared untuk fitur numerik.
    """
    rows = []
    clusters = sorted(df["Cluster"].unique())
    k = len(clusters)
    n_total = len(df)

    for feat in NUMERIC_INFERENTIAL_FEATURES:
        if feat not in df.columns:
            continue
        groups = [df.loc[df["Cluster"] == c, feat].dropna().to_numpy() for c in clusters]
        sw_pvals = [stats.shapiro(g)[1] for g in groups if len(g) >= 3]
        sw_min_p = float(min(sw_pvals)) if sw_pvals else np.nan
        lev_stat, lev_p = stats.levene(*groups, center="median")
        kw_stat, kw_p = stats.kruskal(*groups)
        eps2 = float((kw_stat - k + 1) / (n_total - k)) if n_total > k else 0.0
        eps2_clipped = max(0.0, eps2)

        rows.append(
            {
                "Fitur": feat,
                "Label": FEATURE_LABELS_ID.get(feat, feat),
                "Tipe_Validasi": (
                    "Validasi Eksternal (di luar PCA)"
                    if feat in EXTERNAL_VALIDATION_FEATURES
                    else "Fitur Pembentuk Model (PCA)"
                ),
                "Shapiro_Min_p": sw_min_p,
                "Normal": bool(sw_min_p >= 0.05),
                "Levene_Stat": float(lev_stat),
                "Levene_p": float(lev_p),
                "Homogen": bool(lev_p >= 0.05),
                "Kruskal_H": float(kw_stat),
                "p_value": float(kw_p),
                "Signifikan": bool(kw_p < 0.05),
                "Epsilon_Sq": eps2_clipped,
                "Kategori_Efek": _classify_epsilon_squared(eps2_clipped, float(kw_p)),
            }
        )

    res = pd.DataFrame(rows).sort_values("Epsilon_Sq", ascending=False).reset_index(drop=True)
    return res


def compute_posthoc_mannwhitney(df: pd.DataFrame, feature: str) -> pd.DataFrame:
    """
    Menjalankan uji post-hoc pairwise Mann-Whitney U antar seluruh pasangan klaster
    dengan koreksi Holm-Bonferroni dan rank-biserial correlation.
    """
    if feature not in df.columns:
        return pd.DataFrame()

    clusters = sorted(int(c) for c in df["Cluster"].unique())
    pairs = list(combinations(clusters, 2))
    raw_rows = []
    raw_pvals = []

    for c_a, c_b in pairs:
        arr_a = df.loc[df["Cluster"] == c_a, feature].dropna().to_numpy()
        arr_b = df.loc[df["Cluster"] == c_b, feature].dropna().to_numpy()
        u_stat, p_val = stats.mannwhitneyu(arr_a, arr_b, alternative="two-sided")
        n1, n2 = len(arr_a), len(arr_b)
        rank_biserial = float(1.0 - (2.0 * u_stat) / (n1 * n2)) if (n1 * n2) > 0 else 0.0
        med_a = float(np.median(arr_a))
        med_b = float(np.median(arr_b))
        raw_pvals.append(float(p_val))
        raw_rows.append(
            {
                "Pasangan": f"C{c_a} vs C{c_b}",
                "Cluster_A": c_a,
                "Cluster_B": c_b,
                "Median_A": med_a,
                "Median_B": med_b,
                "Selisih_Median": med_a - med_b,
                "MannWhitney_U": float(u_stat),
                "p_raw": float(p_val),
                "Rank_Biserial_r": rank_biserial,
            }
        )

    adj_pvals = _holm_bonferroni(raw_pvals)
    for row, p_adj in zip(raw_rows, adj_pvals):
        row["p_adj_Holm"] = float(p_adj)
        row["Signifikan"] = bool(p_adj < 0.05)

    return pd.DataFrame(raw_rows)


def compute_categorical_chi2(df: pd.DataFrame) -> pd.DataFrame:
    """
    Menjalankan uji Chi-Square independensi + Cramér's V pada fitur kategorik.
    Jika ada sel dengan frekuensi harapan < 5, menambahkan p-value simulasi Monte Carlo.
    """
    rows = []
    for feat in CATEGORICAL_INFERENTIAL_FEATURES:
        if feat not in df.columns:
            continue
        ct = pd.crosstab(df["Cluster"], df[feat])
        chi2_stat, p_val, dof, expected = stats.chi2_contingency(ct)
        n = int(ct.to_numpy().sum())
        min_dim = min(ct.shape) - 1
        cramers_v = float(np.sqrt(chi2_stat / (n * min_dim))) if (n > 0 and min_dim > 0) else 0.0
        min_expected = float(expected.min())
        low_expected = bool(min_expected < 5.0)
        mc_p = _monte_carlo_chi2_p(ct, float(chi2_stat)) if low_expected else np.nan
        effective_p = float(mc_p) if low_expected else float(p_val)

        rows.append(
            {
                "Fitur": feat,
                "Label": FEATURE_LABELS_ID.get(feat, feat),
                "Tipe_Validasi": (
                    "Validasi Eksternal (di luar PCA)"
                    if feat in EXTERNAL_VALIDATION_FEATURES
                    else "Fitur Pembentuk Model (PCA)"
                ),
                "Chi2": float(chi2_stat),
                "df": int(dof),
                "p_value": float(p_val),
                "p_MonteCarlo": float(mc_p) if not np.isnan(mc_p) else np.nan,
                "p_Efektif": effective_p,
                "Cramers_V": cramers_v,
                "Min_Expected": min_expected,
                "Catatan_Asumsi": (
                    "Min expected < 5; diverifikasi Monte Carlo (10.000 simulasi)"
                    if low_expected
                    else "Asumsi frekuensi harapan >= 5 terpenuhi"
                ),
                "Signifikan": bool(effective_p < 0.05),
            }
        )

    return pd.DataFrame(rows).sort_values("Cramers_V", ascending=False).reset_index(drop=True)


def compute_spearman_summary(df: pd.DataFrame) -> pd.DataFrame:
    """Menghitung korelasi rank Spearman pada pasangan metrik bisnis utama."""
    pairs = [
        ("Total_Purchases", "Total_Spent", "Frekuensi Transaksi vs Total Pengeluaran"),
        ("Income", "Total_Spent", "Pendapatan Tahunan vs Total Pengeluaran"),
        ("Total_Children", "Total_Spent", "Jumlah Tanggungan Anak vs Total Pengeluaran"),
        ("NumWebVisitsMonth", "Total_Spent", "Kunjungan Web/Bulan vs Total Pengeluaran"),
        ("NumDealsPurchases", "Total_Spent", "Transaksi Diskon/Deals vs Total Pengeluaran"),
    ]
    rows = []
    for col_x, col_y, desc in pairs:
        if col_x in df.columns and col_y in df.columns:
            rho, p_val = stats.spearmanr(df[col_x], df[col_y])
            rows.append(
                {
                    "Pasangan": desc,
                    "Variabel_X": col_x,
                    "Variabel_Y": col_y,
                    "Spearman_rho": float(rho),
                    "p_value": float(p_val),
                    "Signifikan": bool(p_val < 0.05),
                }
            )
    return pd.DataFrame(rows)


def compute_cluster_summary(df: pd.DataFrame) -> pd.DataFrame:
    """Menghitung tabel ringkasan populasi, revenue, mean, dan median tiap klaster."""
    g = (
        df.groupby("Cluster")
        .agg(
            Jumlah_Pelanggan=("Cluster", "count"),
            Total_Revenue=("Total_Spent", "sum"),
            Mean_Spent=("Total_Spent", "mean"),
            Median_Spent=("Total_Spent", "median"),
            Mean_Income=("Income", "mean"),
            Median_Income=("Income", "median"),
            Mean_Purchases=("Total_Purchases", "mean"),
            Mean_Store=("NumStorePurchases", "mean"),
            Mean_Web=("NumWebPurchases", "mean"),
            Mean_Catalog=("NumCatalogPurchases", "mean"),
            Mean_Deals=("NumDealsPurchases", "mean"),
            Mean_Web_Visits=("NumWebVisitsMonth", "mean"),
            Mean_Promos=("Total_Promos", "mean"),
            Mean_Recency=("Recency", "mean"),
            Mean_Tenure=("Customer_Tenure", "mean"),
        )
        .reset_index()
    )
    total_n = g["Jumlah_Pelanggan"].sum()
    total_rev = g["Total_Revenue"].sum() or 1.0
    g["Populasi_Pct"] = (g["Jumlah_Pelanggan"] / total_n * 100).round(2)
    g["Revenue_Pct"] = (g["Total_Revenue"] / total_rev * 100).round(2)
    return g


# ---------------------------------------------------------------------------
# Cached Streamlit Wrappers
# ---------------------------------------------------------------------------
@st.cache_data
def get_assumption_and_kruskal(df: pd.DataFrame) -> pd.DataFrame:
    return compute_assumption_and_kruskal(df)


@st.cache_data
def get_posthoc_mannwhitney(df: pd.DataFrame, feature: str) -> pd.DataFrame:
    return compute_posthoc_mannwhitney(df, feature)


@st.cache_data
def get_categorical_chi2(df: pd.DataFrame) -> pd.DataFrame:
    return compute_categorical_chi2(df)


@st.cache_data
def get_spearman_summary(df: pd.DataFrame) -> pd.DataFrame:
    return compute_spearman_summary(df)
