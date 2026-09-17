"""
visualizer.py — Mesin visualisasi interaktif berbasis Plotly.

Menyediakan fungsi-fungsi pembantu untuk membuat chart yang konsisten
secara visual di seluruh tab aplikasi.
"""

from typing import List, Optional

import numpy as np
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

from config.settings import (
    CLUSTER_COLORS,
    CLUSTER_PERSONAS,
    FEATURES_B,
    PURCHASE_CHANNEL_COLS,
    SPENDING_COLS,
)

# ---------------------------------------------------------------------------
# Shared Layout Defaults
# ---------------------------------------------------------------------------
_LAYOUT_DEFAULTS = dict(
    paper_bgcolor="rgba(0,0,0,0)",
    plot_bgcolor="rgba(0,0,0,0)",
    font=dict(family="Inter, sans-serif", color="#FAFAFA"),
    margin=dict(l=40, r=40, t=60, b=40),
    legend=dict(
        bgcolor="rgba(26,31,46,0.8)",
        bordercolor="rgba(108,99,255,0.3)",
        borderwidth=1,
    ),
)


def _apply_defaults(fig: go.Figure, **overrides) -> go.Figure:
    """Menerapkan layout default pada figure Plotly."""
    layout = {**_LAYOUT_DEFAULTS, **overrides}
    fig.update_layout(**layout)
    return fig


# ---------------------------------------------------------------------------
# Dashboard Charts
# ---------------------------------------------------------------------------
def create_cluster_bar(df: pd.DataFrame) -> go.Figure:
    """
    Membuat bar chart distribusi cluster dengan statistik persentase.

    Args:
        df: DataFrame dengan kolom 'Cluster'.

    Returns:
        Figure Plotly bar chart.
    """
    counts = df["Cluster"].value_counts().sort_index()
    total = len(df)
    names = [f"C{i}" for i in counts.index]
    percentages = (counts / total * 100).round(1)
    
    custom_names = [CLUSTER_PERSONAS[i]['name'] for i in counts.index]
    custom_data = np.stack((custom_names, percentages), axis=-1)
    
    colors = [CLUSTER_COLORS[i] for i in counts.index]
    max_count = counts.max()

    fig = go.Figure(
        data=[
            go.Bar(
                x=names,
                y=counts.values,
                customdata=custom_data,
                marker=dict(
                    color=colors,
                    line=dict(color="rgba(255,255,255,0.2)", width=1),
                ),
                text=[f"{val:,} users ({pct}%)" for val, pct in zip(counts.values, percentages)],
                textposition="outside",
                textfont=dict(size=14, color="#FAFAFA"),
                hovertemplate="<b>%{x}: %{customdata[0]}</b><br>Jumlah: %{y} (%{customdata[1]}%)<extra></extra>",
            )
        ]
    )
    _apply_defaults(
        fig,
        title="Distribusi Populasi Pelanggan per Cluster",
        xaxis=dict(title="Cluster"),
        yaxis=dict(
            title="Jumlah Pelanggan",
            gridcolor="rgba(255,255,255,0.1)",
            range=[0, max_count * 1.15],
        ),
        height=310,
        margin=dict(l=40, r=30, t=50, b=40),
    )
    return fig


def create_cluster_heatmap(df: pd.DataFrame) -> go.Figure:
    """
    Membuat Heatmap Rata-rata Fitur per Cluster dengan Row Normalization.
    Menampilkan visualisasi densitas/peringkat per fitur secara relatif
    sekaligus menampilkan angka rata-rata sebenarnya pada tabel.

    Args:
        df: DataFrame pelanggan.

    Returns:
        Figure Plotly heatmap.
    """
    continuous_features = [
        # Demographics
        "Age", "Income", "Customer_Tenure", "Kidhome", "Teenhome",
        # Spending
        "MntWines", "MntFruits", "MntMeatProducts", "MntFishProducts", "MntSweetProducts", "MntGoldProds",
        # Channels
        "NumWebPurchases", "NumCatalogPurchases", "NumStorePurchases",
        # Engagement/Behavior
        "NumWebVisitsMonth", "Recency", "Total_Promos", "NumDealsPurchases"
    ]
    available_features = [f for f in continuous_features if f in df.columns]

    if not available_features:
        return go.Figure()

    # Hitung rata-rata per cluster
    cluster_means = df.groupby("Cluster")[available_features].mean()

    # Transpose agar Fitur di Y-axis (baris) dan Cluster di X-axis (kolom)
    df_heat = cluster_means.T

    # Normalisasi per baris (fitur) agar bisa dibandingkan walau beda skala
    row_min = df_heat.min(axis=1)
    row_max = df_heat.max(axis=1)
    row_range = row_max - row_min
    row_range = row_range.replace(0, 1) # Hindari division by zero
    df_heat_norm = df_heat.sub(row_min, axis=0).div(row_range, axis=0)

    # Label untuk Cluster (menggunakan short name agar tabel kompak)
    cluster_names = [f"C{i}" for i in df_heat.columns]

    # Format angka rata-rata untuk anotasi tabel
    def format_val(feature: str, val: float) -> str:
        if "Income" in feature:
            return f"${val/1000:.1f}k" if val >= 1000 else f"${val:.0f}"
        elif "Spent" in feature or feature.startswith("Mnt"):
            return f"${val:.0f}"
        elif "Tenure" in feature:
            return f"{val:.0f}d"
        elif "Age" in feature:
            return f"{val:.1f}"
        elif "Purchases" in feature or "Visits" in feature or "Deals" in feature:
            return f"{val:.1f}x"
        elif "Promos" in feature or "home" in feature:
            return f"{val:.2f}"
        elif "Recency" in feature:
            return f"{val:.1f}d"
        else:
            return f"{val:.1f}"

    # Buat custom data untuk hover template dan teks anotasi
    custom_text = []
    annotations = []
    
    for y_idx, feature in enumerate(df_heat.index):
        row_text = []
        for x_idx, cluster in enumerate(df_heat.columns):
            raw_val = df_heat.loc[feature, cluster]
            norm_val = df_heat_norm.loc[feature, cluster]
            text_val = format_val(feature, raw_val)
            row_text.append(text_val)
            
            # Tentukan warna teks (kontras)
            text_color = "#111111" if norm_val > 0.6 else "#FAFAFA"
            
            annotations.append(
                dict(
                    x=x_idx,
                    y=y_idx,
                    text=text_val,
                    showarrow=False,
                    font=dict(color=text_color, size=9, family="Inter, sans-serif"),
                )
            )
        custom_text.append(row_text)

    # Custom colorscale: dari Navy Slate gelap (background dashboard) ke Purple brand ke Teal brand
    custom_colorscale = [
        [0.0, "#1A1F2E"],
        [0.5, "#6C63FF"],
        [1.0, "#4ECDC4"]
    ]

    fig = go.Figure(
        data=go.Heatmap(
            z=df_heat_norm.values,
            x=cluster_names,
            y=df_heat.index,
            customdata=custom_text,
            colorscale=custom_colorscale,
            showscale=False, # Sembunyikan colorbar karena normalisasi per baris
            xgap=2,
            ygap=2,
            hovertemplate="<b>%{y} (Cluster %{x})</b><br>Rata-rata: %{customdata}<br>Skor Relatif: %{z:.2f}<extra></extra>"
        )
    )

    _apply_defaults(
        fig,
        title=dict(text=""), # Hapus judul internal agar tidak tumpang tindih
        xaxis=dict(title=dict(text="Cluster", font=dict(size=10)), side="bottom", tickfont=dict(size=9)),
        yaxis=dict(title="", gridcolor="rgba(0,0,0,0)", tickfont=dict(size=9)),
        height=450,
        margin=dict(l=120, r=20, t=10, b=80),
        annotations=annotations
    )

    return fig





def create_revenue_bar(df: pd.DataFrame) -> go.Figure:
    """
    Membuat Horizontal Bar Chart kontribusi total spending (Revenue) per cluster.
    Mematuhi prinsip SWD Bab 2: Zero baseline, perbandingan panjang batang yang presisi,
    dan diurutkan secara teratur.
    """
    if "Cluster" not in df.columns or "Total_Spent" not in df.columns:
        return go.Figure()

    revenue_by_cluster = df.groupby("Cluster")["Total_Spent"].sum().reset_index()
    total_revenue = revenue_by_cluster["Total_Spent"].sum()
    if total_revenue == 0:
        total_revenue = 1

    revenue_by_cluster["Percentage"] = (revenue_by_cluster["Total_Spent"] / total_revenue * 100).round(1)
    # Urutkan ascending agar saat ditampilkan horizontal, nilai terbesar berada di paling atas
    revenue_by_cluster = revenue_by_cluster.sort_values(by="Total_Spent", ascending=True)

    y_labels = [
        f"<b>C{int(row['Cluster'])}: {CLUSTER_PERSONAS.get(int(row['Cluster']), {}).get('name', '')}</b>"
        for _, row in revenue_by_cluster.iterrows()
    ]
    x_values = revenue_by_cluster["Total_Spent"].values
    colors = [CLUSTER_PERSONAS.get(int(row["Cluster"]), {}).get("color", "#888888") for _, row in revenue_by_cluster.iterrows()]
    text_labels = [f"${val:,.0f} ({pct:.1f}%)" for val, pct in zip(x_values, revenue_by_cluster["Percentage"])]

    fig = go.Figure(
        data=[
            go.Bar(
                y=y_labels,
                x=x_values,
                orientation="h",
                marker=dict(
                    color=colors,
                    line=dict(color="rgba(255,255,255,0.2)", width=1),
                ),
                text=text_labels,
                textposition="outside",
                textfont=dict(size=13, color="#FAFAFA"),
                hovertemplate="<b>%{y}</b><br>Total Belanja: $%{x:,.0f}<extra></extra>",
            )
        ]
    )

    max_spent = max(x_values) if len(x_values) > 0 else 0
    _apply_defaults(
        fig,
        title="Kontribusi Revenue per Cluster (Horizontal Bar)",
        xaxis=dict(
            title="Total Pengeluaran ($)",
            gridcolor="rgba(255,255,255,0.08)",
            range=[0, max_spent * 1.3],
            zeroline=True,
            zerolinecolor="rgba(255,255,255,0.15)",
        ),
        yaxis=dict(
            title="",
            gridcolor="rgba(0,0,0,0)",
        ),
        height=310,
        margin=dict(l=30, r=50, t=50, b=40),
    )
    return fig


# Alias untuk backward compatibility jika diperlukan
create_revenue_treemap = create_revenue_bar


def create_value_engagement_scatter(df: pd.DataFrame) -> go.Figure:
    """
    Membuat Scatter Plot 2D perbandingan Value (Average Spent) vs Engagement (Average Purchases).
    Mematuhi prinsip SWD Bab 2: Ukuran marker seragam untuk menghindari distorsi luasan,
    dengan label teks langsung pada tiap titik data dan menonaktifkan legenda untuk
    menghilangkan clutter serta mencegah tumpang tindih.
    """
    required_cols = ["Cluster", "Total_Spent", "Total_Purchases"]
    if not all(col in df.columns for col in required_cols):
        return go.Figure()

    cluster_stats = df.groupby("Cluster").agg(
        Avg_Spent=("Total_Spent", "mean"),
        Avg_Purchases=("Total_Purchases", "mean"),
        Customer_Count=("Cluster", "count")
    ).reset_index()

    fig = go.Figure()

    for _, row in cluster_stats.iterrows():
        c_id = int(row["Cluster"])
        persona = CLUSTER_PERSONAS.get(c_id, {"name": f"Cluster {c_id}", "color": "#888888", "emoji": "👤"})
        n_cust = int(row["Customer_Count"])

        # Posisikan teks label secara strategis pada kuadran masing-masing
        # agar tidak tumpang tindih dengan marker maupun label cluster lain:
        # C0 (x:6, y:100): di atas titiknya sendiri (top center), jauh di kiri C3
        # C3 (x:16, y:674): di kanan-bawah (bottom right), kuadran kosong tanpa cluster lain
        # C1 (x:19, y:1153): di kiri titiknya (middle left), aman dari C2 (di atas) & C3 (di bawah)
        # C2 (x:20, y:1526): di atas titiknya (top center), puncak tertinggi grafik
        if c_id == 0:
            text_pos = "top center"
        elif c_id == 1:
            text_pos = "middle left"
        elif c_id == 2:
            text_pos = "top center"
        else:  # c_id == 3
            text_pos = "bottom right"

        fig.add_trace(
            go.Scatter(
                x=[row["Avg_Purchases"]],
                y=[row["Avg_Spent"]],
                mode="markers+text",
                name=f"C{c_id}: {persona['name']}",
                showlegend=False,
                text=[f"<b>C{c_id}: {persona['name']}</b><br>({n_cust:,} users)"],
                textposition=text_pos,
                textfont=dict(color="#FAFAFA", size=11, family="Inter, sans-serif"),
                marker=dict(
                    color=persona["color"],
                    size=16,
                    opacity=0.9,
                    line=dict(color="#FAFAFA", width=2),
                ),
                hovertemplate=(
                    f"<b>{persona['emoji']} C{c_id}: {persona['name']}</b><br>"
                    f"Rata-rata Transaksi: %{{x:.1f}}x<br>"
                    f"Rata-rata Pengeluaran: $%{{y:,.0f}}<br>"
                    f"Jumlah Pelanggan: {n_cust:,}<extra></extra>"
                )
            )
        )

    max_x = cluster_stats["Avg_Purchases"].max()
    max_y = cluster_stats["Avg_Spent"].max()

    _apply_defaults(
        fig,
        title="Value vs. Engagement (Spending vs. Purchases)",
        showlegend=False,
        xaxis=dict(
            title="Total Transaksi (Engagement)",
            gridcolor="rgba(255,255,255,0.08)",
            range=[-1, max_x + 5],
            zeroline=True,
            zerolinecolor="rgba(255,255,255,0.15)",
        ),
        yaxis=dict(
            title="Total Pengeluaran ($)<br>(Value)",
            gridcolor="rgba(255,255,255,0.08)",
            range=[0, max_y * 1.3],
            zeroline=True,
            zerolinecolor="rgba(255,255,255,0.15)",
        ),
        height=310,
        margin=dict(l=60, r=40, t=70, b=50),
    )
    return fig


# Alias untuk backward compatibility jika diperlukan
create_value_engagement_bubble = create_value_engagement_scatter


def create_product_composition_bar(df: pd.DataFrame) -> go.Figure:
    """
    Membuat Stacked Bar Chart 100% untuk komposisi pengeluaran produk per cluster.
    """
    if "Cluster" not in df.columns or not any(col in df.columns for col in SPENDING_COLS):
        return go.Figure()

    available_spending = [col for col in SPENDING_COLS if col in df.columns]
    cluster_spending = df.groupby("Cluster")[available_spending].mean()
    row_sums = cluster_spending.sum(axis=1).replace(0, 1)
    normalized_spending = cluster_spending.div(row_sums, axis=0) * 100

    fig = go.Figure()

    cat_labels = {
        "MntWines": "Wines",
        "MntFruits": "Fruits",
        "MntMeatProducts": "Meat",
        "MntFishProducts": "Fish",
        "MntSweetProducts": "Sweet",
        "MntGoldProds": "Gold",
    }

    product_colors = ["#6C63FF", "#4ECDC4", "#FFD93D", "#FF6B6B", "#FF9F43", "#A55EEA"]

    for idx, col in enumerate(available_spending):
        clean_name = cat_labels.get(col, col)
        fig.add_trace(
            go.Bar(
                y=[f"C{c}" for c in normalized_spending.index],
                x=normalized_spending[col],
                name=clean_name,
                orientation="h",
                marker=dict(
                    color=product_colors[idx % len(product_colors)],
                    line=dict(color="rgba(255,255,255,0.15)", width=1)
                ),
                hovertemplate=f"<b>{clean_name}</b>: %{{x:.1f}}%<extra></extra>",
            )
        )

    _apply_defaults(
        fig,
        title="Komposisi Pengeluaran Produk per Cluster (100% Stacked)",
        barmode="stack",
        xaxis=dict(
            title="Persentase Pengeluaran (%)",
            gridcolor="rgba(255,255,255,0.08)",
            range=[0, 100],
        ),
        yaxis=dict(
            title="Cluster",
            gridcolor="rgba(0,0,0,0)",
        ),
        height=310,
        margin=dict(l=40, r=30, t=80, b=40),
        legend=dict(
            orientation="h",
            yanchor="bottom",
            y=1.02,
            xanchor="center",
            x=0.5,
            font=dict(size=9),
            bgcolor="rgba(0,0,0,0)",
            borderwidth=0,
        ),
    )
    return fig


# ---------------------------------------------------------------------------
# Profiling Charts
# ---------------------------------------------------------------------------
def create_behavioral_bar(df: pd.DataFrame, cluster_id: int) -> go.Figure:
    """
    Membuat grouped horizontal bar chart untuk membandingkan rata-rata metrik
    perilaku dan kanal pembelian cluster terpilih vs rata-rata global.

    Mematuhi prinsip SWD Bab 2: Menggantikan Radar Chart dengan Bar Chart
    yang memiliki zero baseline dan label nilai yang jelas.

    Args:
        df: DataFrame dengan kolom fitur dan 'Cluster'.
        cluster_id: ID cluster yang akan dianalisis.

    Returns:
        Figure Plotly grouped horizontal bar chart.
    """
    behavioral_items = [
        ("NumStorePurchases", "Toko Fisik"),
        ("NumWebPurchases", "Website"),
        ("NumCatalogPurchases", "Katalog"),
        ("NumDealsPurchases", "Diskon/Deals"),
        ("NumWebVisitsMonth", "Web Visits / Bln"),
        ("Total_Promos", "Respon Promo"),
    ]

    cols = [item[0] for item in behavioral_items if item[0] in df.columns]
    labels = [item[1] for item in behavioral_items if item[0] in df.columns]

    if not cols:
        return go.Figure()

    cluster_data = df[df["Cluster"] == cluster_id]
    cluster_means = [cluster_data[c].mean() for c in cols]
    global_means = [df[c].mean() for c in cols]

    persona = CLUSTER_PERSONAS[cluster_id]
    max_val = max(max(cluster_means), max(global_means)) if cluster_means else 0

    fig = go.Figure()

    # Global Mean Bar
    fig.add_trace(
        go.Bar(
            y=labels,
            x=global_means,
            name="Rata-rata Global",
            orientation="h",
            marker_color="rgba(255,255,255,0.25)",
            text=[f"{v:.1f}" for v in global_means],
            textposition="outside",
            textfont=dict(size=11, color="#AAAAAA"),
        )
    )

    # Cluster Mean Bar
    fig.add_trace(
        go.Bar(
            y=labels,
            x=cluster_means,
            name=f"C{cluster_id}: {persona['name']}",
            orientation="h",
            marker_color=persona["color"],
            text=[f"{v:.1f}" for v in cluster_means],
            textposition="outside",
            textfont=dict(size=12, color="#FAFAFA"),
        )
    )

    _apply_defaults(
        fig,
        title=f"Kanal & Perilaku — {persona['emoji']} {persona['name']}",
        barmode="group",
        xaxis=dict(
            title="Rata-rata Frekuensi / Skor",
            gridcolor="rgba(255,255,255,0.08)",
            range=[0, max_val * 1.35] if max_val > 0 else None,
        ),
        yaxis=dict(
            title="",
            gridcolor="rgba(0,0,0,0)",
        ),
        height=310,
        margin=dict(l=40, r=40, t=80, b=40),
        legend=dict(
            orientation="h",
            yanchor="bottom",
            y=1.02,
            xanchor="center",
            x=0.5,
            font=dict(size=10),
            bgcolor="rgba(0,0,0,0)",
            borderwidth=0,
        ),
    )
    return fig


# Alias untuk backward compatibility
create_radar_chart = create_behavioral_bar


def create_spending_breakdown(df: pd.DataFrame, cluster_id: int) -> go.Figure:
    """
    Membuat grouped bar chart pengeluaran per kategori produk.

    Membandingkan rata-rata cluster vs rata-rata global.

    Args:
        df: DataFrame dengan kolom SPENDING_COLS dan 'Cluster'.
        cluster_id: ID cluster yang akan dianalisis.

    Returns:
        Figure Plotly grouped bar chart.
    """
    available = [c for c in SPENDING_COLS if c in df.columns]
    if not available:
        return go.Figure()

    global_mean = df[available].mean()
    cluster_mean = df[df["Cluster"] == cluster_id][available].mean()
    persona = CLUSTER_PERSONAS[cluster_id]
    max_val = max(global_mean.max(), cluster_mean.max()) if len(available) > 0 else 0

    # Clean labels
    labels = [c.replace("Mnt", "").replace("Products", "").replace("Prods", "") for c in available]

    fig = go.Figure()
    fig.add_trace(
        go.Bar(
            x=labels,
            y=global_mean.values,
            name="Rata-rata Global",
            marker_color="rgba(255,255,255,0.3)",
            text=[f"${v:.0f}" for v in global_mean.values],
            textposition="outside",
        )
    )
    fig.add_trace(
        go.Bar(
            x=labels,
            y=cluster_mean.values,
            name=f"C{cluster_id}: {persona['name']}",
            marker_color=persona["color"],
            text=[f"${v:.0f}" for v in cluster_mean.values],
            textposition="outside",
        )
    )

    _apply_defaults(
        fig,
        title=f"Pengeluaran per Kategori — {persona['emoji']} {persona['name']}",
        barmode="group",
        xaxis=dict(title="Kategori Produk"),
        yaxis=dict(
            title="Rata-rata Pengeluaran ($)",
            gridcolor="rgba(255,255,255,0.1)",
            range=[0, max_val * 1.15] if max_val > 0 else None,
        ),
        height=310,
        margin=dict(l=40, r=30, t=50, b=40),
    )
    return fig


def create_age_distribution(df: pd.DataFrame, cluster_id: int) -> go.Figure:
    """
    Membuat histogram distribusi umur untuk cluster tertentu vs global.

    Args:
        df: DataFrame dengan kolom 'Age' dan 'Cluster'.
        cluster_id: ID cluster yang akan dianalisis.

    Returns:
        Figure Plotly histogram.
    """
    persona = CLUSTER_PERSONAS[cluster_id]
    cluster_data = df[df["Cluster"] == cluster_id]

    fig = go.Figure()
    fig.add_trace(
        go.Histogram(
            x=df["Age"],
            name="Semua Pelanggan",
            marker_color="rgba(255,255,255,0.2)",
            opacity=0.5,
            nbinsx=20,
        )
    )
    fig.add_trace(
        go.Histogram(
            x=cluster_data["Age"],
            name=f"C{cluster_id}: {persona['name']}",
            marker_color=persona["color"],
            opacity=0.7,
            nbinsx=20,
        )
    )

    _apply_defaults(
        fig,
        title=f"Distribusi Usia — {persona['emoji']} {persona['name']}",
        barmode="overlay",
        xaxis=dict(title="Usia (Tahun)"),
        yaxis=dict(title="Jumlah Pelanggan", gridcolor="rgba(255,255,255,0.1)"),
        height=310,
        margin=dict(l=40, r=30, t=50, b=40),
    )
    return fig


def create_income_boxplot(df: pd.DataFrame) -> go.Figure:
    """
    Membuat box plot distribusi pendapatan per cluster.

    Args:
        df: DataFrame dengan kolom 'Income' dan 'Cluster'.

    Returns:
        Figure Plotly box plot.
    """
    fig = go.Figure()
    for cluster_id in sorted(df["Cluster"].unique()):
        persona = CLUSTER_PERSONAS[cluster_id]
        cluster_data = df[df["Cluster"] == cluster_id]
        fig.add_trace(
            go.Box(
                y=cluster_data["Income"],
                name=f"C{cluster_id}: {persona['name']}",
                marker_color=persona["color"],
                boxmean=True,
            )
        )

    _apply_defaults(
        fig,
        title="Distribusi Pendapatan per Cluster",
        yaxis=dict(title="Pendapatan ($)", gridcolor="rgba(255,255,255,0.1)"),
        height=310,
        margin=dict(l=40, r=30, t=50, b=40),
    )
    return fig


def create_education_bar(df: pd.DataFrame, cluster_id: int) -> go.Figure:
    """
    Membuat bar chart distribusi tingkat pendidikan dalam cluster.

    Args:
        df: DataFrame dengan kolom 'Education' dan 'Cluster'.
        cluster_id: ID cluster.

    Returns:
        Figure Plotly bar chart.
    """
    persona = CLUSTER_PERSONAS[cluster_id]

    if "Education" in df.columns:
        col = "Education"
    elif "Education_Level" in df.columns:
        col = "Education_Level"
    else:
        return go.Figure()

    cluster_data = df[df["Cluster"] == cluster_id]
    counts = cluster_data[col].value_counts().sort_index()
    max_count = counts.max() if len(counts) > 0 else 0

    fig = go.Figure(
        data=[
            go.Bar(
                x=[str(v) for v in counts.index],
                y=counts.values,
                marker_color=persona["color"],
                text=counts.values,
                textposition="outside",
            )
        ]
    )

    _apply_defaults(
        fig,
        title=f"Tingkat Pendidikan — {persona['emoji']} {persona['name']}",
        xaxis=dict(title="Pendidikan"),
        yaxis=dict(
            title="Jumlah",
            gridcolor="rgba(255,255,255,0.1)",
            range=[0, max_count * 1.15] if max_count > 0 else None,
        ),
        height=310,
        margin=dict(l=40, r=30, t=50, b=40),
    )
    return fig


# ---------------------------------------------------------------------------
# Helper Functions
# ---------------------------------------------------------------------------
def _hex_to_rgb(hex_color: str) -> str:
    """Mengkonversi hex color ke format 'R,G,B' untuk rgba()."""
    hex_color = hex_color.lstrip("#")
    r, g, b = int(hex_color[0:2], 16), int(hex_color[2:4], 16), int(hex_color[4:6], 16)
    return f"{r},{g},{b}"
