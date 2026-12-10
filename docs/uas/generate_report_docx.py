"""
generate_report_docx.py — Generator dokumen Word (.docx) Laporan UAS
Presentasi Data & Storytelling yang rapi, siap edit, dan siap kumpul.

Membaca data aktual dari docs/uas/outputs/*.csv dan menyematkan gambar 300-DPI
dari docs/uas/figures/*.png.
"""

import os
from typing import List

import pandas as pd
from docx import Document
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Inches, Pt, RGBColor

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
OUT_DIR = os.path.join(BASE_DIR, "outputs")
FIG_DIR = os.path.join(BASE_DIR, "figures")
DOCX_PATH = os.path.join(BASE_DIR, "Laporan_UAS_Presentasi_Data.docx")

NAVY = RGBColor(15, 23, 42)
TEAL = RGBColor(13, 148, 136)
SLATE = RGBColor(71, 85, 105)
DARK_TEXT = RGBColor(30, 41, 59)


def _set_cell_bg(cell, hex_color: str) -> None:
    tcPr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement("w:shd")
    shd.set(qn("w:fill"), hex_color)
    tcPr.append(shd)


def _add_heading(doc: Document, text: str, level: int = 1) -> None:
    p = doc.add_heading(text, level=level)
    for run in p.runs:
        run.font.name = "Calibri"
        run.font.color.rgb = NAVY if level == 1 else TEAL
    p.paragraph_format.space_before = Pt(12 if level == 1 else 8)
    p.paragraph_format.space_after = Pt(4)


def _add_para(doc: Document, text: str, bold_prefix: str = "", italic: bool = False) -> None:
    p = doc.add_paragraph()
    p.paragraph_format.space_after = Pt(6)
    p.paragraph_format.line_spacing = 1.2
    if bold_prefix:
        r_b = p.add_run(bold_prefix)
        r_b.bold = True
        r_b.font.name = "Calibri"
        r_b.font.size = Pt(11)
        r_b.font.color.rgb = NAVY
    r = p.add_run(text)
    r.italic = italic
    r.font.name = "Calibri"
    r.font.size = Pt(11)
    r.font.color.rgb = DARK_TEXT


def _add_bullet(doc: Document, bold_prefix: str, text: str) -> None:
    p = doc.add_paragraph(style="List Bullet")
    p.paragraph_format.space_after = Pt(3)
    p.paragraph_format.line_spacing = 1.15
    if bold_prefix:
        r_b = p.add_run(bold_prefix)
        r_b.bold = True
        r_b.font.name = "Calibri"
        r_b.font.size = Pt(10.5)
        r_b.font.color.rgb = NAVY
    r = p.add_run(text)
    r.font.name = "Calibri"
    r.font.size = Pt(10.5)
    r.font.color.rgb = DARK_TEXT


def _add_callout(doc: Document, title: str, body: str, fill_hex: str = "F1F5F9") -> None:
    tbl = doc.add_table(rows=1, cols=1)
    tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    cell = tbl.cell(0, 0)
    _set_cell_bg(cell, fill_hex)
    p = cell.paragraphs[0]
    p.paragraph_format.space_before = Pt(4)
    p.paragraph_format.space_after = Pt(4)
    r1 = p.add_run(title + "\n")
    r1.bold = True
    r1.font.name = "Calibri"
    r1.font.size = Pt(10.5)
    r1.font.color.rgb = NAVY
    r2 = p.add_run(body)
    r2.font.name = "Calibri"
    r2.font.size = Pt(10.5)
    r2.font.color.rgb = DARK_TEXT
    doc.add_paragraph()


def _add_styled_table(doc: Document, headers: List[str], rows: List[List[str]]) -> None:
    tbl = doc.add_table(rows=len(rows) + 1, cols=len(headers))
    tbl.style = "Table Grid"
    tbl.alignment = WD_TABLE_ALIGNMENT.CENTER

    for idx, h in enumerate(headers):
        c = tbl.rows[0].cells[idx]
        _set_cell_bg(c, "0F172A")
        p = c.paragraphs[0]
        r = p.add_run(h)
        r.bold = True
        r.font.name = "Calibri"
        r.font.size = Pt(9.5)
        r.font.color.rgb = RGBColor(255, 255, 255)

    for r_idx, row_vals in enumerate(rows):
        bg = "F8FAFC" if r_idx % 2 == 1 else "FFFFFF"
        for c_idx, val in enumerate(row_vals):
            c = tbl.rows[r_idx + 1].cells[c_idx]
            _set_cell_bg(c, bg)
            p = c.paragraphs[0]
            r = p.add_run(str(val))
            r.font.name = "Calibri"
            r.font.size = Pt(9.2)
            r.font.color.rgb = DARK_TEXT
    doc.add_paragraph()


def _add_figure(doc: Document, fig_name: str, caption: str, width_in: float = 6.2) -> None:
    path = os.path.join(FIG_DIR, fig_name)
    if os.path.exists(path):
        p_img = doc.add_paragraph()
        p_img.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p_img.add_run().add_picture(path, width=Inches(width_in))
        p_cap = doc.add_paragraph()
        p_cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
        r = p_cap.add_run(caption)
        r.italic = True
        r.font.name = "Calibri"
        r.font.size = Pt(9.5)
        r.font.color.rgb = SLATE


def build_docx() -> str:
    cluster_df = pd.read_csv(os.path.join(OUT_DIR, "cluster_summary.csv"))
    kw_df = pd.read_csv(os.path.join(OUT_DIR, "kruskal_wallis_summary.csv"))
    chi_df = pd.read_csv(os.path.join(OUT_DIR, "chi_square_summary.csv"))
    sp_df = pd.read_csv(os.path.join(OUT_DIR, "spearman_summary.csv"))

    doc = Document()
    for section in doc.sections:
        section.top_margin = Inches(0.85)
        section.bottom_margin = Inches(0.85)
        section.left_margin = Inches(0.9)
        section.right_margin = Inches(0.9)

    # --- SAMPUL RESMI PENS ---
    p_top = doc.add_paragraph()
    p_top.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_top.paragraph_format.space_before = Pt(36)
    r_top = p_top.add_run(
        "UJIAN AKHIR SEMESTER (UAS)\n"
        "MATA KULIAH PRESENTASI DATA DAN STORYTELLING\n\n"
    )
    r_top.bold = True
    r_top.font.size = Pt(15)
    r_top.font.color.rgb = NAVY

    p_sub = doc.add_paragraph()
    p_sub.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r_sub = p_sub.add_run(
        "Evaluasi Dashboard Penugasan 2, Validasi Analisis Inferensia,\n"
        "dan Penerapan Alur Cerita Data pada Segmentasi Pelanggan\n\n\n"
    )
    r_sub.font.size = Pt(13)
    r_sub.font.color.rgb = TEAL
    r_sub.bold = True

    p_id = doc.add_paragraph()
    p_id.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r_id = p_id.add_run(
        "Disusun oleh:\n"
        "Arfi Adi Nugroho\n"
        "NRP 3324600019\n"
        "Kelas: 3 STr Sains Data Terapan A\n\n"
        "Dosen Pengampu:\n"
        "Fitrah Maharani Humaira, S.Si., M.Kom.\n\n\n\n"
        "PROGRAM STUDI SAINS DATA TERAPAN\n"
        "DEPARTEMEN TEKNIK INFORMATIKA DAN KOMPUTER\n"
        "POLITEKNIK ELEKTRONIKA NEGERI SURABAYA\n"
        "TAHUN AKADEMIK 2026/2027"
    )
    r_id.font.size = Pt(11.5)
    r_id.font.color.rgb = DARK_TEXT
    doc.add_page_break()

    # --- BAGIAN 2a: PENDAHULUAN, DATA, INFERENSIA & HASIL DASHBOARD ---
    _add_heading(doc, "BAGIAN 2a — PENDAHULUAN, DATA, ANALISIS INFERENSIA & HASIL DASHBOARD", level=1)
    _add_heading(doc, "2a.1 Pendahuluan (Awal Cerita — Who, What, How & The Big Idea)", level=2)
    _add_para(
        doc,
        "Perusahaan ritel berbasis omnichannel sering menerapkan promosi diskon secara merata ke seluruh basis pelanggan. "
        "Pendekatan seragam ini memicu pemborosan anggaran iklan di segmen berdaya beli rendah sekaligus menggerus margin keuntungan pada pelanggan loyal bernilai tinggi. "
        "Laporan ini menyajikan penyempurnaan menyeluruh dari dashboard Penugasan 2 menjadi solusi analitik beralur cerita (Awal, Tengah, Akhir) yang divalidasi dengan uji statistik inferensia.",
    )
    _add_bullet(doc, "Who (Audiens): ", "Manajemen pemasaran, tim CRM/Retention, dan pengambil keputusan eksekutif.")
    _add_bullet(doc, "What (Keputusan Bisnis): ", "Mengalihkan subsidi diskon massal menjadi proteksi margin VIP, optimasi perputaran stok pada pemburu diskon, dan pencegahan pelanggan pasif (dormancy).")
    _add_bullet(doc, "How (Bukti Data): ", "Pipeline K-Means Clustering (K = 4) tervalidasi uji non-parametrik Kruskal-Wallis, Post-Hoc Mann-Whitney U, Chi-Square, dan korelasi Spearman.")
    _add_callout(
        doc,
        "The Big Idea (Pesan Inti Cerita Data)",
        "Hanya 32,4% pelanggan (Cluster 1 Traditional Affluents & Cluster 2 Absolute Sultans) yang menyumbang 68,3% total pendapatan ($917.114), "
        "sedangkan segmen terbesar Cluster 0 (45,9% populasi) hanya menghasilkan 7,6% pendapatan ($102.581). "
        "Fokuskan anggaran retensi dan pencegahan jeda belanja pada segmen penggerak profit utama tersebut.",
        fill_hex="EFF6FF",
    )

    # --- 2a.2 DATA & METODOLOGI ---
    _add_heading(doc, "2a.2 Data yang Digunakan & Metodologi Pembersihan", level=2)
    _add_para(
        doc,
        "Dataset berasal dari data kampanye pemasaran pelanggan ritel (marketing_campaign.csv) dengan 2.240 baris mentah. "
        "Audit kesesuaian antara notebook pemodelan dan aplikasi dashboard mengidentifikasi 24 baris dengan Income kosong serta 3 outlier ekstrem "
        "(ID 9432 dengan Income $666.666, serta ID 11004 dan ID 1150 dengan Year_Birth < 1900 / usia > 114 tahun). "
        "Setelah disamakan dengan filter notebook (Year_Birth >= 1900 dan Income < 600.000), populasi valid berjumlah 2.213 pelanggan dengan total pendapatan historis $1.343.342.",
    )
    _add_para(
        doc,
        "Pemodelan menggunakan 21 fitur perilaku dan demografi yang diskalakan dengan RobustScaler, direduksi via PCA, dan dikelompokkan dengan K-Means (K = 4) "
        "(Silhouette Score = 0,5012; Davies-Bouldin Index = 0,7714).",
    )

    c_rows = []
    names_map = {
        0: "C0: Budget-Conscious Browsers",
        1: "C1: Traditional Affluents",
        2: "C2: Absolute Sultans",
        3: "C3: Smart Veterans",
    }
    for _, r in cluster_df.iterrows():
        cid = int(r["Cluster"])
        c_rows.append([
            names_map[cid],
            f"{int(r['Jumlah_Pelanggan']):,} ({r['Populasi_Pct']:.2f}%)",
            f"${r['Total_Revenue']:,.0f} ({r['Revenue_Pct']:.2f}%)",
            f"${r['Mean_Spent']:,.1f}",
            f"${r['Median_Spent']:,.1f}",
            f"${r['Median_Income']:,.0f}",
            f"{r['Mean_Purchases']:.1f}x",
        ])
    _add_styled_table(
        doc,
        ["Segmen", "Populasi", "Total Revenue", "Rata-rata Belanja", "Median Belanja", "Median Pendapatan", "Rata-rata Transaksi"],
        c_rows,
    )
    _add_figure(doc, "fig1_populasi_vs_revenue.png", "Gambar 1. Kesenjangan porsi populasi vs kontribusi pendapatan antar segmen (N = 2.213).")

    # --- 2a.3 ANALISIS INFERENSIA (TENGAH CERITA) ---
    _add_heading(doc, "2a.3 Hasil Analisis Inferensia (Tengah Cerita)", level=2)
    _add_para(
        doc,
        "Untuk menguji apakah perbedaan karakteristik keempat klaster bermakna secara statistik, dilakukan uji prasyarat pada 14 fitur numerik. "
        "Seluruh 14 fitur melanggar asumsi normalitas (Shapiro-Wilk per klaster p_min < 10^-12) dan 13 dari 14 fitur melanggar homogenitas varians (Levene p < 0,05). "
        "Oleh karena itu, digunakan uji non-parametrik Kruskal-Wallis H-test dengan ukuran efek Epsilon-squared (ε²) serta uji lanjut Post-Hoc Mann-Whitney U (koreksi Holm-Bonferroni).",
    )

    kw_rows = []
    for _, r in kw_df.iterrows():
        p_txt = "< 0,001" if r["p_value"] < 0.001 else f"{r['p_value']:.3f}"
        kw_rows.append([
            r["Label"],
            "Eksternal" if "Eksternal" in r["Tipe_Validasi"] else "Input PCA",
            f"{r['Kruskal_H']:,.2f}",
            p_txt,
            f"{r['Epsilon_Sq']:.3f}",
            r["Kategori_Efek"],
        ])
    _add_styled_table(
        doc,
        ["Fitur Numerik", "Peran Validasi", "Kruskal-Wallis H", "p-value", "Effect Size (ε²)", "Kategori Efek"],
        kw_rows,
    )
    _add_figure(doc, "fig3_effect_size_kruskal.png", "Gambar 2. Peringkat kekuatan pembeda antar-segmen (ε²) dan sorotan temuan Recency non-signifikan.")

    _add_callout(
        doc,
        "Temuan Kritis Inferensia: Jeda Belanja Terakhir (Recency) Seragam di Semua Segmen (p = 0,956)",
        "Berbeda dengan belanja dan pendapatan, variabel Recency tidak berbeda signifikan antar-klaster (H = 0,32, p = 0,956; seluruh 6 pasangan post-hoc p_adj = 1,000). "
        "Rata-rata jeda belanja terakhir di C0, C1, C2, dan C3 sama-sama berkisar di 48,5–49,5 hari. "
        "Implikasi bisnisnya: pelanggan bernilai tertinggi (C1 dan C2) memiliki kerentanan menjadi pasif (dormant) yang setara dengan segmen lainnya, sehingga sistem pengingat retensi proaktif wajib diterapkan ke segmen VIP.",
        fill_hex="FFF7ED",
    )

    _add_heading(doc, "Uji Asosiasi Kategorik (Chi-Square) & Korelasi Rank Spearman", level=3)
    chi_rows = []
    for _, r in chi_df.iterrows():
        p_eff = "< 0,001" if r["p_Efektif"] < 0.001 else f"{r['p_Efektif']:.3f}"
        chi_rows.append([
            r["Label"],
            f"{r['Chi2']:.2f} (df={int(r['df'])})",
            p_eff,
            f"{r['Cramers_V']:.3f}",
            r["Catatan_Asumsi"],
            "Ya" if r["Signifikan"] else "Tidak",
        ])
    _add_styled_table(
        doc,
        ["Fitur Kategorik", "Chi-Square (df)", "p-value Efektif", "Cramér's V", "Catatan Asumsi", "Signifikan"],
        chi_rows,
    )

    sp_rows = []
    for _, r in sp_df.iterrows():
        p_txt = "< 0,001" if r["p_value"] < 0.001 else f"{r['p_value']:.3f}"
        sp_rows.append([r["Pasangan"], f"{r['Spearman_rho']:.3f}", p_txt, "Signifikan" if r["Signifikan"] else "Tidak Signifikan"])
    _add_styled_table(doc, ["Pasangan Metrik (Spearman)", "Koefisien ρ", "p-value", "Status"], sp_rows)
    _add_figure(doc, "fig5_spearman_paradox.png", "Gambar 3. Paradoks kunjungan website (ρ = -0,476) dan transaksi diskon (ρ = -0,015, tidak signifikan) terhadap total pengeluaran.")

    _add_para(
        doc,
        "Catatan Epistemik: Seluruh hasil uji statistik di atas mengindikasikan asosiasi statistik dan tingkat separabilitas antar-segmen, bukan hubungan sebab-akibat. "
        "Mengingat klaster dibentuk dari 21 fitur model (post-selection inference), variabel eksternal di luar input PCA seperti Total_Spent (ε² = 0,788), "
        "Total_Purchases (ε² = 0,729), dan Total_Children (Cramér's V = 0,348) menjadi tolok ukur validasi yang lebih objektif.",
        bold_prefix="Keterbatasan & Kejujuran Metodologis: ",
        italic=True,
    )

    # --- 2a.4 HASIL DASHBOARD & EVALUASI (SUB-CPMK.4) ---
    _add_heading(doc, "2a.4 Hasil Dashboard & Evaluasi Penugasan 2 → UAS (Sub-CPMK.4)", level=2)
    _add_para(
        doc,
        "Pada Penugasan 2 sebelumnya, perbaikan difokuskan pada Storytelling with Data Bab 1–2 (menambahkan Big Idea Banner dan mengganti Treemap, Bubble, serta Snake Plot). "
        "Pada evaluasi UAS tahap lanjut menggunakan 4 prinsip desain Sub-CPMK.4 (Affordances, Accessibility, Aesthetics, Acceptance), ditemukan sejumlah celah yang diperbaiki pada versi UAS (v3):",
    )
    eval_rows = [
        [
            "Affordances",
            "Warna pelangi seragam tanpa fokus; judul menyebut nama tipe chart; bar populasi tidak urut; gridlines redundan; Income Boxplot tidak menyorot klaster aktif.",
            "Penerapan strategic color highlighting (aksen fokus vs muted slate) + kontrol Sorot Fokus Segmen; action titles; bar urut menurun + label langsung; boxplot menyorot segmen aktif.",
        ],
        [
            "Accessibility",
            "Kontras teks #888 (~4,2:1 < WCAG AA); font 9px; nama kolom Python mentah (MntWines, Kidhome); histogram usia pakai frekuensi absolut; bahasa campur ID–EN.",
            "Dual-Theme Toggle (Mode Gelap & Mode Terang) berstandar kontras >= WCAG AA + palet colorblind-safe; font minimal 11px; label Bahasa Indonesia; histogram usia berbasis persentase + median.",
        ],
        [
            "Aesthetics",
            "Margin atas grafik tidak sejajar (t=50/70/80); heatmap 18 baris sesak; kartu strategi height tetap 260px; banner teks panjang & tumpang-tindih konten antar-tab.",
            "Tinggi & margin per baris diseragamkan; heatmap dikelompokkan tematik (height=560); kartu strategi responsif; struktur dirampingkan menjadi 4 tab proporsional tanpa angka (Ringkasan Eksekutif, Profil Segmen, Rekomendasi Strategis, Pemetaan Segmen).",
        ],
        [
            "Acceptance",
            "Klaim banner Tugas 2 keliru menulis '>80%' revenue (aktual: 68,27%); data_loader.py meloloskan 3 outlier ekstrem ($666.666 & usia >114); KPI awal hanya statistik deskriptif tanpa leading/counter-metric; input predictor manual 21 field.",
            "Angka dihitung dinamis (N = 2.213); parity filter outlier notebook; upgrade 4 KPI Hybrid (Total Pendapatan $1.34M / 68,3% C1-C2, Pelanggan Valid 2.213, Leading Risk VIP Pasif 55,6%, Counter-Metric Diskon VIP 8,3%); uji inferensia dipisah ke Laporan/PPT agar dashboard fokus bisnis; 4 Preset 1-klik.",
        ],
    ]
    _add_styled_table(doc, ["Prinsip Desain", "Evaluasi Dashboard Penugasan 2 (Before)", "Perbaikan Versi UAS (After)"], eval_rows)

    _add_figure(doc, "fig2_value_vs_engagement.png", "Gambar 4. Pemetaan Value vs Engagement segmen dengan garis referensi rata-rata global.")
    _add_figure(doc, "fig4_income_spent_boxplot.png", "Gambar 5. Distribusi Pendapatan dan Total Pengeluaran setelah pembersihan outlier ekstrem $666.666.")
    _add_callout(
        doc,
        "[SLOT SCREENSHOT LIVE DASHBOARD UAS — 4 TAB UTAMA]",
        "Tempelkan tangkapan layar aplikasi Streamlit final (Mode Gelap / Mode Terang) untuk tab Ringkasan Eksekutif, Profil Segmen, Rekomendasi Strategis, dan Pemetaan Segmen sebelum mengonversi laporan ke PDF.",
        fill_hex="F8FAFC",
    )

    # --- 2a.5 REKOMENDASI STRATEGIS (AKHIR CERITA) ---
    _add_heading(doc, "2a.5 Rekomendasi Strategis & Penutup (Akhir Cerita)", level=2)
    _add_bullet(doc, "1. Lindungi Mesin Profit (C1 & C2 — 68,3% Revenue): ", "Prioritaskan layanan personal toko fisik, katalog premium, dan paket bundling Wine & Daging tanpa diskon umum; aktifkan pemicu re-engagement proaktif bila Recency > 45 hari.")
    _add_bullet(doc, "2. Optimalkan Volume & Stok (C3 — 24,1% Revenue): ", "Salurkan kupon diskon terarah untuk produk konsumsi cepat dan paket rumah tangga dengan anak remaja guna menjaga perputaran stok.")
    _add_bullet(doc, "3. Efisiensi Biaya Akuisisi (C0 — 45,9% Populasi, 7,6% Revenue): ", "Pangkas belanja iklan berbayar mahal; gunakan otomatisasi email edukatif berbiaya rendah untuk mengonversi pengunjung website menjadi pembeli awal produk esensial.")

    # --- BAGIAN 2b, 2c, 2d: LINK DASHBOARD, TOOLS, VIDEO, PPT ---
    _add_heading(doc, "BAGIAN 2b — LINK DASHBOARD & KETERANGAN TOOLS (POIN 2b)", level=1)
    _add_bullet(doc, "Link Dashboard v1 (Sebelum Penugasan 2): ", "https://absd-customer-seg.streamlit.app/")
    _add_bullet(doc, "Link Dashboard v2 (Sesudah Penugasan 2 — SWD Bab 1–2): ", "https://customer-seg-after.streamlit.app/")
    _add_bullet(doc, "Link Dashboard v3 (Perbaikan UAS Final — feat/uas-final-refactor): ", "[ISI LINK STREAMLIT COMMUNITY CLOUD VERSI UAS FINAL]")
    _add_bullet(doc, "Keterangan Tools Dashboard: ", "Python 3.13, Streamlit (framework web interaktif 1.44+), Plotly (grafik interaktif Dual-Theme), Scikit-Learn (pipeline RobustScaler + PCA + K-Means), SciPy (analisis inferensia non-parametrik & Chi-Square), Pandas & NumPy, serta Streamlit Community Cloud.")

    _add_heading(doc, "BAGIAN 2c — LINK VIDEO PRESENTASI <= 10 MENIT (POIN 2c)", level=1)
    _add_bullet(doc, "Link Video Presentasi (<= 10 Menit): ", "[ISI LINK VIDEO YOUTUBE / GOOGLE DRIVE — HYBRID PPT CANVA 12 SLIDE + LIVE DEMO 4 TAB (~8 MENIT 30 DETIK)]")

    _add_heading(doc, "BAGIAN 2d — PPT / POSTER (POIN 2d)", level=1)
    _add_bullet(doc, "Link Desain PPT Canva (12 Slide Executive Light, 16:9): ", "https://canva.link/p1fwe3p4z3vxfmk")
    _add_bullet(doc, "File Ekspor PPTX Canva & Cadangan: ", "docs/uas/Presentasi_UAS_Canva_12Slide.pptx (ekspor langsung Canva 12 slide) & Presentasi_UAS_Customer_Segmentation.pptx.")

    # --- SOAL 3: PROYEK KELOMPOK (SOAL 3a-3e) ---
    _add_heading(doc, "SOAL 3 — REFLEKSI PROYEK KELOMPOK (3a–3e — 30 POIN)", level=1)
    _add_callout(
        doc,
        "Panduan Pengisian Bagian 3a–3e (Silakan Lengkapi Sebelum Pengumpulan)",
        "a. Nomor Kelompok & Tema Proyek:\n"
        "   [ISI: Kelompok ..., dengan tema '...']\n\n"
        "b. Peran Anda dalam Pengerjaan Tugas Kelompok:\n"
        "   [ISI: Uraikan peran teknis maupun koordinasi Anda secara spesifik]\n\n"
        "c. Kendala dalam Pengerjaan Tugas Kelompok:\n"
        "   [ISI: Jelaskan kendala data/teknis/komunikasi tim dan solusi yang diambil]\n\n"
        "d. Status Draft Jurnal, Nama Jurnal Tujuan, & Lampiran:\n"
        "   [ISI: Sudah disusun / dalam finalisasi; target jurnal: ...; lampirkan file draft jurnal]\n\n"
        "e. Kelompok Lain yang Paling Menarik & Lengkap Penjelasannya:\n"
        "   [ISI: Kelompok ... (Tema: ...); jelaskan keunggulan alur cerita data, kejelasan visualisasi, bukti analisis, dan penyampaian presenternya]",
        fill_hex="FEFCE8",
    )

    try:
        doc.save(DOCX_PATH)
        return DOCX_PATH
    except PermissionError:
        fallback_path = os.path.join(BASE_DIR, "Laporan_UAS_Presentasi_Data_Final.docx")
        doc.save(fallback_path)
        return fallback_path


if __name__ == "__main__":
    out = build_docx()
    print("DOCX generated:", out)
