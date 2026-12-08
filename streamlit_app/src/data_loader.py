"""
data_loader.py — Pemuatan, pembersihan, dan persiapan data historis pelanggan.

Memuat CSV, menerapkan filter outlier sesuai notebook training (Year_Birth >= 1900
dan Income < 600.000 -> N = 2.213), melakukan feature engineering yang diperlukan,
dan menambahkan kolom Cluster melalui batch inference.
"""

import logging
from typing import Dict

import pandas as pd
import streamlit as st

from config.settings import (
    DATA_PATH,
    EDUCATION_MAP,
    FEATURES_B,
    MARITAL_MAP,
    PROMO_COLS,
    PURCHASE_CHANNEL_COLS,
    SPENDING_COLS,
)
from src.inference import predict_cluster_batch

logger = logging.getLogger(__name__)


def _engineer_features(df: pd.DataFrame) -> pd.DataFrame:
    """
    Melakukan feature engineering sesuai pipeline notebook.

    Membuat kolom-kolom turunan yang diperlukan model:
    - Age, Education_Level, Living_With, Customer_Tenure
    - Total_Spent, Total_Purchases, Total_Promos, Total_Children
    """
    data = df.copy()

    # Age (jika belum ada, hitung dari Year_Birth)
    if "Age" not in data.columns and "Year_Birth" in data.columns:
        data["Age"] = 2014 - data["Year_Birth"]

    # Education_Level
    if "Education_Level" not in data.columns and "Education" in data.columns:
        data["Education_Level"] = data["Education"].map(EDUCATION_MAP).fillna(1)

    # Living_With
    if "Living_With" not in data.columns and "Marital_Status" in data.columns:
        data["Living_With"] = data["Marital_Status"].map(MARITAL_MAP).fillna(0)

    # Customer_Tenure
    if "Customer_Tenure" not in data.columns and "Dt_Customer" in data.columns:
        data["Dt_Customer"] = pd.to_datetime(data["Dt_Customer"], format="mixed")
        data["Customer_Tenure"] = (data["Dt_Customer"].max() - data["Dt_Customer"]).dt.days

    # Total_Spent
    if "Total_Spent" not in data.columns:
        available_mnt = [c for c in SPENDING_COLS if c in data.columns]
        if available_mnt:
            data["Total_Spent"] = data[available_mnt].sum(axis=1)

    # Total_Purchases
    if "Total_Purchases" not in data.columns:
        available_purch = [c for c in PURCHASE_CHANNEL_COLS if c in data.columns]
        if available_purch:
            data["Total_Purchases"] = data[available_purch].sum(axis=1)

    # Total_Promos
    if "Total_Promos" not in data.columns:
        available_promo = [c for c in PROMO_COLS if c in data.columns]
        if available_promo:
            data["Total_Promos"] = data[available_promo].sum(axis=1)

    # Total_Children
    if "Total_Children" not in data.columns:
        kid = data.get("Kidhome", 0)
        teen = data.get("Teenhome", 0)
        data["Total_Children"] = kid + teen

    return data


def compute_data_cleaning_summary() -> Dict[str, int]:
    """Menghitung ringkasan audit pembersihan data tanpa bergantung pada cache Streamlit."""
    raw_df = pd.read_csv(DATA_PATH)
    raw_rows = len(raw_df)
    non_null_df = raw_df.dropna()
    non_null_rows = len(non_null_df)
    missing_rows = raw_rows - non_null_rows

    outlier_birth_rows = int((non_null_df["Year_Birth"] < 1900).sum()) if "Year_Birth" in non_null_df.columns else 0
    outlier_income_rows = int((non_null_df["Income"] >= 600_000).sum()) if "Income" in non_null_df.columns else 0

    clean_df = non_null_df.copy()
    if "Year_Birth" in clean_df.columns:
        clean_df = clean_df[clean_df["Year_Birth"] >= 1900]
    if "Income" in clean_df.columns:
        clean_df = clean_df[clean_df["Income"] < 600_000]

    clean_rows = len(clean_df)
    removed_outliers = non_null_rows - clean_rows

    return {
        "raw_rows": raw_rows,
        "missing_rows": missing_rows,
        "non_null_rows": non_null_rows,
        "outlier_birth_rows": outlier_birth_rows,
        "outlier_income_rows": outlier_income_rows,
        "removed_outliers": removed_outliers,
        "clean_rows": clean_rows,
    }


@st.cache_data
def get_data_cleaning_summary() -> Dict[str, int]:
    """Versi ter-cache dari ringkasan audit pembersihan data untuk tampilan UI."""
    return compute_data_cleaning_summary()


def load_clean_customer_dataframe() -> pd.DataFrame:
    """Memuat CSV, menyaring missing values & outlier ekstrem, lalu melakukan feature engineering."""
    df = pd.read_csv(DATA_PATH)
    logger.info("Loaded %d rows from %s", len(df), DATA_PATH)

    # Hapus baris yang mengandung NaN (seperti 24 baris missing Income)
    df = df.dropna()

    # Parity filter outlier ekstrem sesuai notebook Revisi_ABSD_Customer_segementation.ipynb (Cell 42)
    if "Year_Birth" in df.columns:
        df = df[df["Year_Birth"] >= 1900]
    if "Income" in df.columns:
        df = df[df["Income"] < 600_000]

    df = df.reset_index(drop=True)
    df = _engineer_features(df)
    return df


@st.cache_data
def load_customer_data() -> pd.DataFrame:
    """
    Memuat data pelanggan bersih (N = 2.213), melakukan feature engineering,
    dan menambahkan kolom Cluster melalui batch inference.
    """
    df = load_clean_customer_dataframe()

    if "Cluster" not in df.columns:
        missing = [f for f in FEATURES_B if f not in df.columns]
        if missing:
            logger.warning("Missing features for clustering: %s", missing)
        else:
            df["Cluster"] = predict_cluster_batch(df)
            logger.info("Cluster labels assigned via batch inference (%d rows).", len(df))

    return df
