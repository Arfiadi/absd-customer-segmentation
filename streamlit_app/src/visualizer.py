"""
visualizer.py — Mesin visualisasi interaktif berbasis Plotly (SWD + Sub-CPMK.4).

Menyediakan visualisasi yang mematuhi prinsip Affordances, Accessibility,
Aesthetics, dan Acceptance dengan dukungan Dual-Theme (Dark/Light WCAG AA),
palet colorblind-safe, strategic highlighting, action titles, dan label Indonesia.
"""

from typing import Iterable, Optional

import numpy as np
import pandas as pd
import plotly.graph_objects as go

from config.settings import (
    CLUSTER_PERSONAS,
    FEATURE_LABELS_ID,
    PRODUCT_SHORT_LABELS_ID,
    PURCHASE_CHANNEL_COLS,
    SPENDING_COLS,
    get_cluster_color,
    get_theme,
)


def _apply_defaults(fig: go.Figure, theme_mode: str = "dark", **overrides) -> go.Figure:
    """Menerapkan layout default adaptif terhadap mode tema ('dark' atau 'light')."""
    theme = get_theme(theme_mode)
    default_title = dict(
        font=dict(family="Inter, sans-serif", color=theme["text_primary"], size=15),
        x=0.0,
        xanchor="left",
    )
    if "title" in overrides and isinstance(overrides["title"], dict):
        overrides["title"] = {**default_title, **overrides["title"]}

    default_axis_title_font = dict(size=12, color=theme["text_primary"])
    default_xaxis = dict(
        automargin=True,
        tickfont=dict(size=11, color=theme["text_secondary"]),
        title=dict(font=default_axis_title_font),
    )
    default_yaxis = dict(
        automargin=True,
        tickfont=dict(size=11, color=theme["text_secondary"]),
        title=dict(font=default_axis_title_font),
    )
    for axis_key, default_axis in (("xaxis", default_xaxis), ("yaxis", default_yaxis)):
        if axis_key in overrides and isinstance(overrides[axis_key], dict):
            axis_ov = overrides[axis_key]
            merged = {**default_axis, **axis_ov}
            if isinstance(axis_ov.get("tickfont"), dict):
                merged["tickfont"] = {**default_axis["tickfont"], **axis_ov["tickfont"]}
            title_val = axis_ov.get("title")
            title_font_ov = axis_ov.get("title_font") if isinstance(axis_ov.get("title_font"), dict) else {}
            if isinstance(title_val, str):
                merged["title"] = dict(text=title_val, font={**default_axis_title_font, **title_font_ov})
            elif isinstance(title_val, dict):
                merged_font = {**default_axis_title_font, **title_font_ov, **(title_val.get("font") or {})}
                merged["title"] = {**title_val, "font": merged_font}
            elif title_font_ov:
                merged["title"] = dict(font={**default_axis_title_font, **title_font_ov})
            merged.pop("title_font", None)
            overrides[axis_key] = merged

    defaults = dict(
        template="plotly_white" if theme_mode == "light" else "plotly_dark",
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font=dict(family="Inter, sans-serif", color=theme["text_primary"], size=12),
        title=default_title,
        xaxis=default_xaxis,
        yaxis=default_yaxis,
        margin=dict(l=24, r=28, t=72, b=36),
        legend=dict(
            bgcolor=theme["legend_bg"],
            bordercolor=theme["border"],
            borderwidth=1,
            font=dict(size=11, color=theme["text_primary"]),
        ),
    )
    layout = {**defaults, **overrides}
    fig.update_layout(**layout)
    return fig


def _resolve_cluster_bar_color(
    cluster_id: int,
    focus_clusters: Optional[Iterable[int]],
    theme_mode: str,
) -> str:
    """Mengembalikan warna aksen jika klaster disorot, atau warna muted jika sebagai konteks."""
    theme = get_theme(theme_mode)
    if focus_clusters is None:
        return get_cluster_color(cluster_id, theme_mode)
    focus_set = set(focus_clusters)
    if cluster_id in focus_set:
        return get_cluster_color(cluster_id, theme_mode)
    return theme["muted_bar"]


# ---------------------------------------------------------------------------
# Tab 1: Executive Dashboard Charts
# ---------------------------------------------------------------------------
def create_cluster_bar(
    df: pd.DataFrame,
    focus_clusters: Optional[Iterable[int]] = None,
    theme_mode: str = "dark",
) -> go.Figure:
    """
    Horizontal bar chart distribusi populasi pelanggan (urut menurun) dengan direct labels
    dan tanpa sumbu X/gridlines redundan (SWD Decluttering).
    """
    theme = get_theme(theme_mode)
    counts = df["Cluster"].value_counts()
    total = len(df) or 1

    # Urut ascending agar bar terbesar tampil di paling atas pada orientasi horizontal
    summary = (
        pd.DataFrame({"Cluster": counts.index.astype(int), "Count": counts.values})
        .assign(Pct=lambda d: (d["Count"] / total * 100).round(1))
        .sort_values("Count", ascending=True)
    )

    y_labels = [f"C{cid}: {CLUSTER_PERSONAS[cid]['name']}" for cid in summary["Cluster"]]
    colors = [_resolve_cluster_bar_color(cid, focus_clusters, theme_mode) for cid in summary["Cluster"]]
    text_labels = [f"{cnt:,} ({pct:.1f}%)" for cnt, pct in zip(summary["Count"], summary["Pct"])]

    c0_pct = float(summary.loc[summary["Cluster"] == 0, "Pct"].iloc[0]) if (summary["Cluster"] == 0).any() else 0.0
    title_text = (
        f"C0 Mendominasi {c0_pct:.1f}% Populasi Pelanggan"
        "<br><span style='font-size:12px;color:" + theme["text_secondary"] + "'>"
        "Jumlah dan porsi pelanggan tiap segmen (N = " + f"{total:,}" + ")</span>"
    )

    fig = go.Figure(
        data=[
            go.Bar(
                y=y_labels,
                x=summary["Count"],
                orientation="h",
                marker=dict(color=colors, line=dict(color=theme["border"], width=1)),
                text=text_labels,
                textposition="outside",
                textfont=dict(size=12, color=theme["text_primary"]),
                cliponaxis=False,
                hovertemplate="<b>%{y}</b><br>Jumlah: %{x:,} pelanggan<extra></extra>",
            )
        ]
    )

    max_count = float(summary["Count"].max()) if len(summary) else 1.0
    _apply_defaults(
        fig,
        theme_mode=theme_mode,
        title=dict(text=title_text),
        xaxis=dict(visible=False, range=[0, max_count * 1.32]),
        yaxis=dict(title="", tickfont=dict(size=12, color=theme["text_primary"]), gridcolor="rgba(0,0,0,0)"),
        height=340,
        margin=dict(l=20, r=30, t=76, b=28),
    )
    return fig


def create_revenue_bar(
    df: pd.DataFrame,
    focus_clusters: Optional[Iterable[int]] = None,
    theme_mode: str = "dark",
) -> go.Figure:
    """
    Horizontal bar chart kontribusi total spending (Revenue) per cluster (urut menurun)
    dengan strategic highlighting pada segmen Profit Engine.
    """
    if "Cluster" not in df.columns or "Total_Spent" not in df.columns:
        return go.Figure()

    theme = get_theme(theme_mode)
    rev_df = df.groupby("Cluster")["Total_Spent"].sum().reset_index()
    rev_df["Cluster"] = rev_df["Cluster"].astype(int)
    total_rev = float(rev_df["Total_Spent"].sum()) or 1.0
    rev_df["Pct"] = (rev_df["Total_Spent"] / total_rev * 100).round(1)
    rev_df = rev_df.sort_values("Total_Spent", ascending=True)

    c12_rev_pct = float(df.loc[df["Cluster"].isin([1, 2]), "Total_Spent"].sum() / total_rev * 100)
    c12_pop_pct = float(df["Cluster"].isin([1, 2]).mean() * 100)

    y_labels = [f"C{cid}: {CLUSTER_PERSONAS[cid]['name']}" for cid in rev_df["Cluster"]]
    colors = [_resolve_cluster_bar_color(cid, focus_clusters, theme_mode) for cid in rev_df["Cluster"]]
    text_labels = [f"${val:,.0f} ({pct:.1f}%)" for val, pct in zip(rev_df["Total_Spent"], rev_df["Pct"])]

    title_text = (
        f"C1 & C2 Menyumbang {c12_rev_pct:.1f}% Revenue dari {c12_pop_pct:.1f}% Pelanggan"
        "<br><span style='font-size:12px;color:" + theme["text_secondary"] + "'>"
        "Total pengeluaran historis ($) dan kontribusi per segmen</span>"
    )

    fig = go.Figure(
        data=[
            go.Bar(
                y=y_labels,
                x=rev_df["Total_Spent"],
                orientation="h",
                marker=dict(color=colors, line=dict(color=theme["border"], width=1)),
                text=text_labels,
                textposition="outside",
                textfont=dict(size=12, color=theme["text_primary"]),
                cliponaxis=False,
                hovertemplate="<b>%{y}</b><br>Total Pengeluaran: $%{x:,.0f}<extra></extra>",
            )
        ]
    )

    max_spent = float(rev_df["Total_Spent"].max()) if len(rev_df) else 1.0
    _apply_defaults(
        fig,
        theme_mode=theme_mode,
        title=dict(text=title_text),
        xaxis=dict(visible=False, range=[0, max_spent * 1.38]),
        yaxis=dict(title="", tickfont=dict(size=12, color=theme["text_primary"]), gridcolor="rgba(0,0,0,0)"),
        height=340,
        margin=dict(l=20, r=30, t=76, b=28),
    )
    return fig


create_revenue_treemap = create_revenue_bar


def create_value_engagement_scatter(
    df: pd.DataFrame,
    focus_clusters: Optional[Iterable[int]] = None,
    theme_mode: str = "dark",
) -> go.Figure:
    """
    Scatter Plot 2D Value (Rata-rata Belanja) vs Engagement (Rata-rata Transaksi)
    dengan garis referensi rata-rata global dan direct labeling anti-tumpang-tindih.
    """
    required_cols = ["Cluster", "Total_Spent", "Total_Purchases"]
    if not all(col in df.columns for col in required_cols):
        return go.Figure()

    theme = get_theme(theme_mode)
    global_avg_spent = float(df["Total_Spent"].mean())
    global_avg_purch = float(df["Total_Purchases"].mean())

    stats_df = (
        df.groupby("Cluster")
        .agg(
            Avg_Spent=("Total_Spent", "mean"),
            Avg_Purchases=("Total_Purchases", "mean"),
            Customer_Count=("Cluster", "count"),
        )
        .reset_index()
    )

    fig = go.Figure()

    # Garis referensi rata-rata global sebagai panduan kuadran
    fig.add_vline(
        x=global_avg_purch,
        line_dash="dot",
        line_color=theme["zero_line"],
        line_width=1.5,
        annotation_text=f"Rata-rata Transaksi ({global_avg_purch:.1f}x)",
        annotation_position="bottom right",
        annotation_font=dict(size=10, color=theme["text_muted"]),
    )
    fig.add_hline(
        y=global_avg_spent,
        line_dash="dot",
        line_color=theme["zero_line"],
        line_width=1.5,
        annotation_text=f"Rata-rata Belanja (${global_avg_spent:,.0f})",
        annotation_position="top left",
        annotation_font=dict(size=10, color=theme["text_muted"]),
    )

    pos_map = {0: "top center", 1: "middle left", 2: "top center", 3: "bottom right"}
    focus_set = set(focus_clusters) if focus_clusters is not None else {0, 1, 2, 3}

    for _, row in stats_df.iterrows():
        c_id = int(row["Cluster"])
        persona = CLUSTER_PERSONAS[c_id]
        n_cust = int(row["Customer_Count"])
        is_focused = c_id in focus_set
        marker_color = _resolve_cluster_bar_color(c_id, focus_clusters, theme_mode)
        label_color = theme["text_primary"] if is_focused else theme["text_muted"]

        fig.add_trace(
            go.Scatter(
                x=[row["Avg_Purchases"]],
                y=[row["Avg_Spent"]],
                mode="markers+text",
                name=f"C{c_id}: {persona['name']}",
                showlegend=False,
                text=[f"<b>C{c_id}: {persona['name']}</b><br>({n_cust:,} plg)"],
                textposition=pos_map.get(c_id, "top center"),
                textfont=dict(color=label_color, size=11, family="Inter, sans-serif"),
                marker=dict(
                    color=marker_color,
                    size=17 if is_focused else 13,
                    opacity=0.95 if is_focused else 0.7,
                    line=dict(color=theme["marker_outline"], width=2),
                ),
                hovertemplate=(
                    f"<b>{persona['emoji']} C{c_id}: {persona['name']}</b><br>"
                    f"Rata-rata Transaksi: %{{x:.1f}}x<br>"
                    f"Rata-rata Pengeluaran: $%{{y:,.0f}}<br>"
                    f"Jumlah Pelanggan: {n_cust:,}<extra></extra>"
                ),
            )
        )

    max_x = float(stats_df["Avg_Purchases"].max())
    max_y = float(stats_df["Avg_Spent"].max())
    title_text = (
        "C1 & C2 Unggul di Kuadran Nilai dan Frekuensi Tinggi"
        "<br><span style='font-size:12px;color:" + theme["text_secondary"] + "'>"
        "Perbandingan rata-rata pengeluaran ($) vs frekuensi transaksi tiap segmen</span>"
    )

    _apply_defaults(
        fig,
        theme_mode=theme_mode,
        title=dict(text=title_text),
        showlegend=False,
        xaxis=dict(
            title="Rata-rata Frekuensi Transaksi (x)",
            gridcolor=theme["grid"],
            range=[0, max_x + 4],
            showline=True,
            linecolor=theme["zero_line"],
            zeroline=True,
            zerolinecolor=theme["zero_line"],
            tickfont=dict(size=11, color=theme["text_secondary"]),
        ),
        yaxis=dict(
            title="Rata-rata Pengeluaran ($)",
            gridcolor=theme["grid"],
            range=[0, max_y * 1.34],
            showline=True,
            linecolor=theme["zero_line"],
            zeroline=True,
            zerolinecolor=theme["zero_line"],
            tickfont=dict(size=11, color=theme["text_secondary"]),
        ),
        height=360,
        margin=dict(l=54, r=32, t=76, b=46),
    )
    return fig


create_value_engagement_bubble = create_value_engagement_scatter


def create_product_composition_bar(df: pd.DataFrame, theme_mode: str = "dark") -> go.Figure:
    """
    100% Stacked Horizontal Bar komposisi belanja produk per klaster.
    Menyorot 2 kategori dominan (Wine & Daging) yang menguasai ~70%-85% belanja.
    """
    if "Cluster" not in df.columns or not any(col in df.columns for col in SPENDING_COLS):
        return go.Figure()

    theme = get_theme(theme_mode)
    ordered_cols = ["MntWines", "MntMeatProducts", "MntGoldProds", "MntFishProducts", "MntFruits", "MntSweetProducts"]
    available_spending = [col for col in ordered_cols if col in df.columns]

    cluster_spending = df.groupby("Cluster")[available_spending].mean()
    # Urut dari segmen bernilai tertinggi ke terendah (tampil atas -> bawah)
    order_c = [c for c in [0, 3, 1, 2] if c in cluster_spending.index]
    cluster_spending = cluster_spending.loc[order_c]

    row_sums = cluster_spending.sum(axis=1).replace(0, 1)
    normalized = cluster_spending.div(row_sums, axis=0) * 100

    # Palet strategic highlight: Wine & Daging menyala jelas; 4 kategori minor bernuansa kalem terbedakan
    if theme_mode == "light":
        cat_colors = {
            "MntWines": "#0369A1",
            "MntMeatProducts": "#D95F02",
            "MntGoldProds": "#B45309",
            "MntFishProducts": "#64748B",
            "MntFruits": "#94A3B8",
            "MntSweetProducts": "#CBD5E1",
        }
        minor_text_color = "#0F172A"
    else:
        cat_colors = {
            "MntWines": "#38BDF8",
            "MntMeatProducts": "#F97316",
            "MntGoldProds": "#EAB308",
            "MntFishProducts": "#64748B",
            "MntFruits": "#475569",
            "MntSweetProducts": "#334155",
        }
        minor_text_color = "#F8FAFC"

    fig = go.Figure()
    y_labels = [f"C{int(c)}: {CLUSTER_PERSONAS[int(c)]['short_name'].split(': ')[1]}" for c in normalized.index]

    for col in available_spending:
        clean_name = PRODUCT_SHORT_LABELS_ID.get(col, col)
        vals = normalized[col].to_numpy()
        is_dominant = col in {"MntWines", "MntMeatProducts"}
        bar_texts = [f"{v:.0f}%" if (is_dominant or v >= 10.0) else "" for v in vals]
        txt_color = "#0F172A" if (is_dominant and theme_mode == "dark") else (
            "#FFFFFF" if (is_dominant and theme_mode == "light") else minor_text_color
        )

        fig.add_trace(
            go.Bar(
                y=y_labels,
                x=vals,
                name=clean_name,
                orientation="h",
                marker=dict(color=cat_colors.get(col, theme["muted_bar"]), line=dict(color=theme["bg_main"], width=1)),
                text=bar_texts,
                textposition="inside",
                insidetextanchor="middle",
                textfont=dict(size=11, color=txt_color, family="Inter, sans-serif"),
                hovertemplate=f"<b>{clean_name}</b>: %{{x:.1f}}%<extra></extra>",
            )
        )

    title_text = (
        "Wine & Daging Mendominasi 70%–85% Belanja di Seluruh Segmen"
        "<br><span style='font-size:12px;color:" + theme["text_secondary"] + "'>"
        "Proporsi rata-rata pengeluaran per kategori produk (100%)</span>"
    )

    _apply_defaults(
        fig,
        theme_mode=theme_mode,
        title=dict(text=title_text),
        barmode="stack",
        xaxis=dict(title="Porsi Pengeluaran (%)", gridcolor=theme["grid"], range=[0, 100], tickfont=dict(size=11)),
        yaxis=dict(title="", gridcolor="rgba(0,0,0,0)", tickfont=dict(size=12)),
        height=375,
        margin=dict(l=24, r=24, t=76, b=78),
        legend=dict(
            orientation="h",
            yanchor="top",
            y=-0.22,
            xanchor="center",
            x=0.5,
            traceorder="normal",
            font=dict(size=11, color=theme["text_primary"]),
            bgcolor="rgba(0,0,0,0)",
            borderwidth=0,
        ),
    )
    return fig


# ---------------------------------------------------------------------------
# Tab 2: Profiling Charts
# ---------------------------------------------------------------------------
def create_cluster_heatmap(df: pd.DataFrame, theme_mode: str = "dark") -> go.Figure:
    """
    Heatmap komparasi profil seluruh fitur dengan normalisasi per baris, label fitur
    Bahasa Indonesia manusiawi, dikelompokkan secara tematik, dan font >= 11px.
    """
    theme = get_theme(theme_mode)
    # Urut terbalik (bawah -> atas) agar di plot Y dari atas tampil: Belanja -> Kanal -> Perilaku -> Demografi
    grouped_features = [
        # Demografi
        "Age", "Income", "Customer_Tenure", "Kidhome", "Teenhome",
        # Perilaku & Promo
        "Recency", "NumWebVisitsMonth", "NumDealsPurchases", "Total_Promos",
        # Kanal Pembelian
        "NumCatalogPurchases", "NumWebPurchases", "NumStorePurchases",
        # Pengeluaran Produk
        "MntGoldProds", "MntSweetProducts", "MntFishProducts", "MntFruits", "MntMeatProducts", "MntWines",
    ]
    available_features = [f for f in grouped_features if f in df.columns]
    if not available_features:
        return go.Figure()

    cluster_means = df.groupby("Cluster")[available_features].mean()
    df_heat = cluster_means.T

    row_min = df_heat.min(axis=1)
    row_max = df_heat.max(axis=1)
    row_range = (row_max - row_min).replace(0, 1)
    df_heat_norm = df_heat.sub(row_min, axis=0).div(row_range, axis=0)

    cluster_names = [CLUSTER_PERSONAS[int(c)]["short_name"] for c in df_heat.columns]
    y_labels = [FEATURE_LABELS_ID.get(f, f).replace(" ($)", "") for f in df_heat.index]

    def format_val(feature: str, val: float) -> str:
        if "Income" in feature:
            return f"${val / 1000:.1f}k" if val >= 1000 else f"${val:.0f}"
        if "Spent" in feature or feature.startswith("Mnt"):
            return f"${val:,.0f}"
        if "Tenure" in feature or "Recency" in feature:
            return f"{val:.0f} hr"
        if "Age" in feature:
            return f"{val:.1f} th"
        if "Purchases" in feature or "Visits" in feature or "Deals" in feature:
            return f"{val:.1f}x"
        return f"{val:.2f}"

    custom_text = []
    annotations = []
    for y_idx, feature in enumerate(df_heat.index):
        row_text = []
        for x_idx, cluster in enumerate(df_heat.columns):
            raw_val = float(df_heat.loc[feature, cluster])
            norm_val = float(df_heat_norm.loc[feature, cluster])
            text_val = format_val(feature, raw_val)
            row_text.append(text_val)

            if theme_mode == "light":
                txt_color = "#FFFFFF" if norm_val > 0.58 else "#0F172A"
            else:
                txt_color = "#0F172A" if norm_val > 0.65 else "#F8FAFC"

            annotations.append(
                dict(
                    x=x_idx,
                    y=y_idx,
                    text=text_val,
                    showarrow=False,
                    font=dict(color=txt_color, size=11, family="Inter, sans-serif"),
                )
            )
        custom_text.append(row_text)

    fig = go.Figure(
        data=go.Heatmap(
            z=df_heat_norm.values,
            x=cluster_names,
            y=y_labels,
            customdata=custom_text,
            colorscale=theme["heatmap_scale"],
            showscale=False,
            xgap=3,
            ygap=3,
            hovertemplate="<b>%{y} (%{x})</b><br>Rata-rata: %{customdata}<br>Skor Relatif: %{z:.2f}<extra></extra>",
        )
    )

    _apply_defaults(
        fig,
        theme_mode=theme_mode,
        title=dict(
            text="Peta Karakteristik Fitur per Segmen (Normalisasi Per Baris)"
            "<br><span style='font-size:12px;color:" + theme["text_secondary"] + "'>"
            "Warna lebih pekat menandakan nilai relatif tertinggi pada baris fitur tersebut</span>"
        ),
        xaxis=dict(title="", side="bottom", tickfont=dict(size=12, color=theme["text_primary"])),
        yaxis=dict(title="", gridcolor="rgba(0,0,0,0)", tickfont=dict(size=11, color=theme["text_primary"])),
        height=560,
        margin=dict(l=175, r=24, t=76, b=42),
        annotations=annotations,
    )
    return fig


def create_behavioral_bar(df: pd.DataFrame, cluster_id: int, theme_mode: str = "dark") -> go.Figure:
    """Grouped horizontal bar perbandingan kanal & perilaku segmen terpilih vs rata-rata global."""
    theme = get_theme(theme_mode)
    behavioral_items = [
        ("NumStorePurchases", "Toko Fisik (x)"),
        ("NumWebPurchases", "Website (x)"),
        ("NumCatalogPurchases", "Katalog (x)"),
        ("NumDealsPurchases", "Diskon / Deals (x)"),
        ("NumWebVisitsMonth", "Kunjungan Web / Bln"),
        ("Total_Promos", "Respon Kampanye Promo"),
    ]
    available = [(c, lbl) for c, lbl in behavioral_items if c in df.columns]
    if not available:
        return go.Figure()

    cluster_data = df[df["Cluster"] == cluster_id]
    rows = []
    for col, lbl in available:
        rows.append(
            {
                "Label": lbl,
                "ClusterVal": float(cluster_data[col].mean()),
                "GlobalVal": float(df[col].mean()),
            }
        )
    plot_df = pd.DataFrame(rows).sort_values("ClusterVal", ascending=True)

    persona = CLUSTER_PERSONAS[cluster_id]
    c_color = get_cluster_color(cluster_id, theme_mode)
    max_val = float(max(plot_df["ClusterVal"].max(), plot_df["GlobalVal"].max()))

    fig = go.Figure()
    fig.add_trace(
        go.Bar(
            y=plot_df["Label"],
            x=plot_df["GlobalVal"],
            name="Rata-rata Global",
            orientation="h",
            marker_color=theme["muted_bar_soft"],
            text=[f"{v:.1f}" for v in plot_df["GlobalVal"]],
            textposition="outside",
            textfont=dict(size=11, color=theme["text_secondary"]),
            cliponaxis=False,
        )
    )
    fig.add_trace(
        go.Bar(
            y=plot_df["Label"],
            x=plot_df["ClusterVal"],
            name=persona["short_name"],
            orientation="h",
            marker_color=c_color,
            text=[f"{v:.1f}" for v in plot_df["ClusterVal"]],
            textposition="outside",
            textfont=dict(size=11, color=theme["text_primary"]),
            cliponaxis=False,
        )
    )

    _apply_defaults(
        fig,
        theme_mode=theme_mode,
        title=dict(text=f"Kanal & Perilaku Belanja — {persona['short_name']}"),
        barmode="group",
        xaxis=dict(visible=False, range=[0, max_val * 1.28] if max_val > 0 else None),
        yaxis=dict(title="", gridcolor="rgba(0,0,0,0)", tickfont=dict(size=11)),
        height=340,
        margin=dict(l=20, r=30, t=88, b=24),
        legend=dict(
            orientation="h",
            yanchor="bottom",
            y=1.01,
            xanchor="left",
            x=0.0,
            font=dict(size=11, color=theme["text_primary"]),
            bgcolor="rgba(0,0,0,0)",
            borderwidth=0,
        ),
    )
    return fig


create_radar_chart = create_behavioral_bar


def create_spending_breakdown(df: pd.DataFrame, cluster_id: int, theme_mode: str = "dark") -> go.Figure:
    """Grouped bar pengeluaran per kategori produk segmen terpilih vs rata-rata global."""
    theme = get_theme(theme_mode)
    available = [c for c in SPENDING_COLS if c in df.columns]
    if not available:
        return go.Figure()

    global_mean = df[available].mean()
    cluster_mean = df[df["Cluster"] == cluster_id][available].mean()
    plot_df = pd.DataFrame(
        {
            "Label": [PRODUCT_SHORT_LABELS_ID.get(c, c) for c in available],
            "ClusterVal": cluster_mean.values,
            "GlobalVal": global_mean.values,
        }
    ).sort_values("ClusterVal", ascending=False)

    persona = CLUSTER_PERSONAS[cluster_id]
    c_color = get_cluster_color(cluster_id, theme_mode)
    max_val = float(max(plot_df["ClusterVal"].max(), plot_df["GlobalVal"].max()))

    fig = go.Figure()
    fig.add_trace(
        go.Bar(
            x=plot_df["Label"],
            y=plot_df["GlobalVal"],
            name="Rata-rata Global",
            marker_color=theme["muted_bar_soft"],
            text=[f"${v:.0f}" for v in plot_df["GlobalVal"]],
            textposition="outside",
            textfont=dict(size=11, color=theme["text_secondary"]),
            cliponaxis=False,
        )
    )
    fig.add_trace(
        go.Bar(
            x=plot_df["Label"],
            y=plot_df["ClusterVal"],
            name=persona["short_name"],
            marker_color=c_color,
            text=[f"${v:.0f}" for v in plot_df["ClusterVal"]],
            textposition="outside",
            textfont=dict(size=11, color=theme["text_primary"]),
            cliponaxis=False,
        )
    )

    _apply_defaults(
        fig,
        theme_mode=theme_mode,
        title=dict(text=f"Rata-rata Belanja Produk — {persona['short_name']}"),
        barmode="group",
        xaxis=dict(title="", tickfont=dict(size=11)),
        yaxis=dict(visible=False, range=[0, max_val * 1.24] if max_val > 0 else None),
        height=340,
        margin=dict(l=20, r=20, t=88, b=36),
        legend=dict(
            orientation="h",
            yanchor="bottom",
            y=1.01,
            xanchor="left",
            x=0.0,
            font=dict(size=11, color=theme["text_primary"]),
            bgcolor="rgba(0,0,0,0)",
            borderwidth=0,
        ),
    )
    return fig


def create_age_distribution(df: pd.DataFrame, cluster_id: int, theme_mode: str = "dark") -> go.Figure:
    """
    Histogram distribusi usia berbasis proporsi persen (histnorm='percent') dengan garis
    median klaster vs global agar segmen kecil (C2) tetap dapat dibandingkan secara adil.
    """
    theme = get_theme(theme_mode)
    persona = CLUSTER_PERSONAS[cluster_id]
    c_color = get_cluster_color(cluster_id, theme_mode)
    cluster_data = df[df["Cluster"] == cluster_id]

    med_global = float(df["Age"].median())
    med_cluster = float(cluster_data["Age"].median())

    fig = go.Figure()
    fig.add_trace(
        go.Histogram(
            x=df["Age"],
            name="Semua Pelanggan (%)",
            histnorm="percent",
            marker_color=theme["muted_bar_soft"],
            opacity=0.75,
            nbinsx=18,
            hovertemplate="Usia %{x} th<br>Porsi Global: %{y:.1f}%<extra></extra>",
        )
    )
    fig.add_trace(
        go.Histogram(
            x=cluster_data["Age"],
            name=f"{persona['short_name']} (%)",
            histnorm="percent",
            marker_color=c_color,
            opacity=0.65,
            nbinsx=18,
            hovertemplate="Usia %{x} th<br>Porsi Segmen: %{y:.1f}%<extra></extra>",
        )
    )

    fig.add_vline(
        x=med_global,
        line_dash="dot",
        line_color=theme["text_muted"],
        line_width=1.5,
        annotation_text=f"Median Global: {med_global:.0f} th",
        annotation_position="top left",
        annotation_yshift=-22,
        annotation_font=dict(size=10, color=theme["text_secondary"]),
    )
    fig.add_vline(
        x=med_cluster,
        line_dash="solid",
        line_color=c_color,
        line_width=2,
        annotation_text=f"Median C{cluster_id}: {med_cluster:.0f} th",
        annotation_position="top right",
        annotation_yshift=4,
        annotation_font=dict(size=11, color=c_color),
    )

    _apply_defaults(
        fig,
        theme_mode=theme_mode,
        title=dict(text=f"Proporsi Distribusi Usia — {persona['short_name']} (Median {med_cluster:.0f} th)"),
        barmode="overlay",
        xaxis=dict(title="Usia (Tahun) — Rentang Utama 18–85 th", range=[16, 86], tickfont=dict(size=11)),
        yaxis=dict(title="Persentase Pelanggan (%)", gridcolor=theme["grid"], tickfont=dict(size=11)),
        height=340,
        margin=dict(l=48, r=24, t=88, b=44),
        legend=dict(
            orientation="h",
            yanchor="bottom",
            y=1.01,
            xanchor="left",
            x=0.0,
            font=dict(size=11, color=theme["text_primary"]),
            bgcolor="rgba(0,0,0,0)",
            borderwidth=0,
        ),
    )
    return fig


def create_education_bar(df: pd.DataFrame, cluster_id: int, theme_mode: str = "dark") -> go.Figure:
    """Bar chart distribusi tingkat pendidikan dalam klaster terpilih (urut menurun)."""
    theme = get_theme(theme_mode)
    persona = CLUSTER_PERSONAS[cluster_id]
    c_color = get_cluster_color(cluster_id, theme_mode)

    col = "Education" if "Education" in df.columns else ("Education_Level" if "Education_Level" in df.columns else None)
    if col is None:
        return go.Figure()

    cluster_data = df[df["Cluster"] == cluster_id]
    counts = cluster_data[col].value_counts()
    total_c = len(cluster_data) or 1
    pcts = (counts / total_c * 100).round(1)
    max_count = float(counts.max()) if len(counts) > 0 else 1.0

    fig = go.Figure(
        data=[
            go.Bar(
                x=[str(v) for v in counts.index],
                y=counts.values,
                marker_color=c_color,
                text=[f"{val:,} ({pct:.1f}%)" for val, pct in zip(counts.values, pcts.values)],
                textposition="outside",
                textfont=dict(size=11, color=theme["text_primary"]),
                cliponaxis=False,
            )
        ]
    )

    _apply_defaults(
        fig,
        theme_mode=theme_mode,
        title=dict(text=f"Sebaran Tingkat Pendidikan — {persona['short_name']}"),
        xaxis=dict(title="", tickfont=dict(size=11)),
        yaxis=dict(visible=False, range=[0, max_count * 1.24]),
        height=340,
        margin=dict(l=20, r=20, t=72, b=36),
    )
    return fig


def create_income_boxplot(
    df: pd.DataFrame,
    selected_cluster: Optional[int] = None,
    theme_mode: str = "dark",
) -> go.Figure:
    """
    Boxplot distribusi pendapatan per cluster (bebas outlier $666.666)
    dengan sorotan pada cluster yang sedang dipilih user.
    """
    theme = get_theme(theme_mode)
    fig = go.Figure()
    for cid in sorted(int(c) for c in df["Cluster"].unique()):
        persona = CLUSTER_PERSONAS[cid]
        cluster_data = df[df["Cluster"] == cid]
        is_selected = selected_cluster is None or cid == selected_cluster
        color = get_cluster_color(cid, theme_mode) if is_selected else theme["muted_bar"]

        fig.add_trace(
            go.Box(
                y=cluster_data["Income"],
                name=f"C{cid}: {persona['name']}",
                marker_color=color,
                boxmean=True,
                opacity=0.95 if is_selected else 0.55,
                showlegend=False,
            )
        )

    _apply_defaults(
        fig,
        theme_mode=theme_mode,
        title=dict(
            text="Pendapatan C1 & C2 Berada di Atas $70 Ribu, Jauh Melampaui C0"
            "<br><span style='font-size:12px;color:" + theme["text_secondary"] + "'>"
            "Distribusi pendapatan tahunan ($) setelah pembersihan anomali ekstrem (N = " + f"{len(df):,}" + ")</span>"
        ),
        yaxis=dict(
            title="Pendapatan Tahunan ($)",
            gridcolor=theme["grid"],
            tickfont=dict(size=11, color=theme["text_secondary"]),
        ),
        xaxis=dict(
            title="",
            tickfont=dict(size=11, color=theme["text_primary"]),
        ),
        height=350,
        margin=dict(l=54, r=24, t=76, b=36),
    )
    return fig


# ---------------------------------------------------------------------------
# Tab 3: Inferential Validation Charts [NEW]
# ---------------------------------------------------------------------------
def create_effect_size_bar(kw_df: pd.DataFrame, theme_mode: str = "dark") -> go.Figure:
    """
    Horizontal bar peringkat Effect Size (epsilon-squared) uji Kruskal-Wallis,
    memisahkan pembeda utama, sedang/kecil, dan fitur non-signifikan (Recency).
    """
    theme = get_theme(theme_mode)
    plot_df = kw_df.sort_values("Epsilon_Sq", ascending=True).copy()

    colors = []
    for _, row in plot_df.iterrows():
        if not row["Signifikan"]:
            colors.append(theme["danger"])
        elif row["Epsilon_Sq"] >= 0.50:
            colors.append(theme["accent_alt"])
        elif row["Epsilon_Sq"] >= 0.14:
            colors.append(theme["accent"])
        else:
            colors.append(theme["muted_bar"])

    labels_text = [
        f"ε² = {eps:.3f} (Tidak Signifikan, p = {p:.3f})"
        if not sig
        else f"ε² = {eps:.3f} ({kat})"
        for eps, p, sig, kat in zip(
            plot_df["Epsilon_Sq"], plot_df["p_value"], plot_df["Signifikan"], plot_df["Kategori_Efek"]
        )
    ]

    fig = go.Figure(
        data=[
            go.Bar(
                y=plot_df["Label"],
                x=plot_df["Epsilon_Sq"],
                orientation="h",
                marker=dict(color=colors, line=dict(color=theme["border"], width=1)),
                text=labels_text,
                textposition="outside",
                textfont=dict(size=11, color=theme["text_primary"]),
                cliponaxis=False,
                customdata=np.stack((plot_df["Kruskal_H"], plot_df["Tipe_Validasi"]), axis=-1),
                hovertemplate=(
                    "<b>%{y}</b><br>"
                    "Kruskal-Wallis H: %{customdata[0]:.2f}<br>"
                    "Effect Size ε²: %{x:.3f}<br>"
                    "Peran: %{customdata[1]}<extra></extra>"
                ),
            )
        ]
    )

    _apply_defaults(
        fig,
        theme_mode=theme_mode,
        title=dict(
            text="Kekuatan Pembeda Antar-Segmen (Effect Size ε² — Kruskal-Wallis)"
            "<br><span style='font-size:12px;color:" + theme["text_secondary"] + "'>"
            "Total Pengeluaran & Produk paling tajam memisahkan klaster; Jeda Belanja Terakhir (Recency) tidak berbeda signifikan</span>"
        ),
        xaxis=dict(title="Epsilon-squared (ε²)", range=[0, 1.08], gridcolor=theme["grid"], tickfont=dict(size=11)),
        yaxis=dict(title="", gridcolor="rgba(0,0,0,0)", tickfont=dict(size=11)),
        height=490,
        margin=dict(l=185, r=36, t=78, b=42),
    )
    return fig


def create_posthoc_matrix(posthoc_df: pd.DataFrame, feature_label: str, theme_mode: str = "dark") -> go.Figure:
    """
    Matriks 4x4 hasil Post-Hoc Mann-Whitney U (terkoreksi Holm-Bonferroni) yang menampilkan
    selisih median (Baris - Kolom) dan tanda signifikansi statistik.
    """
    theme = get_theme(theme_mode)
    clusters = [0, 1, 2, 3]
    names = [f"C{c}" for c in clusters]
    z_mat = np.zeros((4, 4), dtype=float)
    text_mat = [["—" for _ in range(4)] for _ in range(4)]

    for _, row in posthoc_df.iterrows():
        i, j = int(row["Cluster_A"]), int(row["Cluster_B"])
        p_adj = float(row["p_adj_Holm"])
        diff_ij = float(row["Median_A"] - row["Median_B"])
        sig_tag = "***" if p_adj < 0.001 else ("**" if p_adj < 0.01 else ("*" if p_adj < 0.05 else "ns"))

        z_mat[i, j] = -np.log10(max(p_adj, 1e-12)) if p_adj < 0.05 else 0.0
        z_mat[j, i] = z_mat[i, j]
        text_mat[i][j] = f"Δ {diff_ij:+,.1f}<br>({sig_tag})"
        text_mat[j][i] = f"Δ {-diff_ij:+,.1f}<br>({sig_tag})"

    annotations = []
    max_z = float(z_mat.max()) or 1.0
    for r in range(4):
        for c in range(4):
            norm_z = z_mat[r, c] / max_z
            if theme_mode == "light":
                t_col = "#FFFFFF" if norm_z > 0.5 else "#0F172A"
            else:
                t_col = "#0F172A" if norm_z > 0.65 else "#F8FAFC"
            annotations.append(
                dict(x=c, y=r, text=text_mat[r][c], showarrow=False, font=dict(size=11, color=t_col))
            )

    fig = go.Figure(
        data=go.Heatmap(
            z=z_mat,
            x=names,
            y=names,
            colorscale=theme["posthoc_scale"],
            showscale=False,
            xgap=3,
            ygap=3,
            hoverinfo="skip",
        )
    )

    _apply_defaults(
        fig,
        theme_mode=theme_mode,
        title=dict(
            text=f"Matriks Pairwise Post-Hoc — {feature_label}"
            "<br><span style='font-size:12px;color:" + theme["text_secondary"] + "'>"
            "Selisih median (Baris − Kolom) & signifikansi Holm-Bonferroni (*** p<0,001, ns = tdk sig.)</span>"
        ),
        xaxis=dict(side="bottom", tickfont=dict(size=12)),
        yaxis=dict(autorange="reversed", tickfont=dict(size=12), gridcolor="rgba(0,0,0,0)"),
        height=350,
        margin=dict(l=40, r=20, t=78, b=38),
        annotations=annotations,
    )
    return fig


def create_feature_comparison_box(df: pd.DataFrame, feature: str, theme_mode: str = "dark") -> go.Figure:
    """Boxplot distribusi 4 klaster untuk fitur yang dipilih pada eksplorator inferensia."""
    theme = get_theme(theme_mode)
    label = FEATURE_LABELS_ID.get(feature, feature)
    fig = go.Figure()

    for cid in sorted(int(c) for c in df["Cluster"].unique()):
        persona = CLUSTER_PERSONAS[cid]
        fig.add_trace(
            go.Box(
                y=df.loc[df["Cluster"] == cid, feature],
                name=persona["short_name"],
                marker_color=get_cluster_color(cid, theme_mode),
                boxmean=True,
                showlegend=False,
            )
        )

    _apply_defaults(
        fig,
        theme_mode=theme_mode,
        title=dict(text=f"Distribusi Antar-Klaster — {label}"),
        yaxis=dict(title=label, gridcolor=theme["grid"], tickfont=dict(size=11)),
        xaxis=dict(title="", tickfont=dict(size=11)),
        height=350,
        margin=dict(l=54, r=20, t=72, b=36),
    )
    return fig


# ---------------------------------------------------------------------------
# Tab 5: Live Predictor Position Chart [NEW]
# ---------------------------------------------------------------------------
def create_predictor_position_chart(
    df: pd.DataFrame,
    user_spent: float,
    user_purchases: float,
    predicted_cluster: int,
    theme_mode: str = "dark",
) -> go.Figure:
    """Menampilkan posisi pelanggan baru di atas sebaran 4 segmen (Pengeluaran vs Transaksi)."""
    theme = get_theme(theme_mode)
    fig = go.Figure()

    for cid in sorted(int(c) for c in df["Cluster"].unique()):
        sub = df[df["Cluster"] == cid]
        persona = CLUSTER_PERSONAS[cid]
        c_color = get_cluster_color(cid, theme_mode)
        fig.add_trace(
            go.Scatter(
                x=sub["Total_Purchases"],
                y=sub["Total_Spent"],
                mode="markers",
                name=persona["short_name"],
                marker=dict(color=c_color, size=6, opacity=0.28),
                hoverinfo="skip",
            )
        )

    pred_persona = CLUSTER_PERSONAS[predicted_cluster]
    pred_color = get_cluster_color(predicted_cluster, theme_mode)
    fig.add_trace(
        go.Scatter(
            x=[user_purchases],
            y=[user_spent],
            mode="markers+text",
            name="Pelanggan Baru Anda",
            text=[f"<b>Pelanggan Baru → C{predicted_cluster}</b>"],
            textposition="top center",
            textfont=dict(size=12, color=theme["text_primary"]),
            marker=dict(
                symbol="star",
                size=20,
                color=pred_color,
                line=dict(color=theme["text_primary"], width=2),
            ),
            hovertemplate=(
                f"<b>Pelanggan Baru ({pred_persona['name']})</b><br>"
                "Total Transaksi: %{x}x<br>"
                "Total Pengeluaran: $%{y:,.0f}<extra></extra>"
            ),
        )
    )

    _apply_defaults(
        fig,
        theme_mode=theme_mode,
        title=dict(text=f"Posisi Pelanggan Baru vs Populasi Segmen (Segmen: {pred_persona['short_name']})"),
        xaxis=dict(title="Total Transaksi (x)", gridcolor=theme["grid"], tickfont=dict(size=11)),
        yaxis=dict(title="Total Pengeluaran ($)", gridcolor=theme["grid"], tickfont=dict(size=11)),
        height=385,
        margin=dict(l=54, r=24, t=64, b=82),
        legend=dict(
            orientation="h",
            yanchor="top",
            y=-0.22,
            xanchor="center",
            x=0.5,
            font=dict(size=11, color=theme["text_primary"]),
            bgcolor="rgba(0,0,0,0)",
            borderwidth=0,
        ),
    )
    return fig


def _hex_to_rgb(hex_color: str) -> str:
    """Mengkonversi hex color ke format 'R,G,B' untuk rgba()."""
    hex_color = hex_color.lstrip("#")
    r, g, b = int(hex_color[0:2], 16), int(hex_color[2:4], 16), int(hex_color[4:6], 16)
    return f"{r},{g},{b}"
