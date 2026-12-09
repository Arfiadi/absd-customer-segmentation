"""
generate_pptx.py — Generator Slide Presentasi UAS (.pptx) format Widescreen 16:9
untuk gaya penyampaian Hybrid PPT + Live Demo (<= 10 menit).

Jalankan via:
    uv run --with python-pptx python docs/uas/generate_pptx.py
"""

import os
from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import PP_ALIGN
from pptx.util import Inches, Pt

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
FIG_DIR = os.path.join(BASE_DIR, "figures")
PPTX_PATH = os.path.join(BASE_DIR, "Presentasi_UAS_Customer_Segmentation.pptx")

# Palet Bersih & High-Contrast (WCAG AA)
BG_LIGHT = RGBColor(248, 250, 252)
WHITE = RGBColor(255, 255, 255)
NAVY = RGBColor(15, 23, 42)
SLATE = RGBColor(51, 65, 85)
MUTED = RGBColor(100, 116, 139)
TEAL = RGBColor(13, 148, 136)
BLUE = RGBColor(3, 105, 161)
ORANGE = RGBColor(217, 95, 2)
AMBER = RGBColor(180, 83, 9)
BORDER = RGBColor(203, 213, 225)


def _set_bg(slide, color: RGBColor = BG_LIGHT) -> None:
    fill = slide.background.fill
    fill.solid()
    fill.fore_color.rgb = color


def _add_header(slide, tag: str, title: str, subtitle: str = "") -> None:
    tb_tag = slide.shapes.add_textbox(Inches(0.6), Inches(0.32), Inches(11.8), Inches(0.3))
    p_tag = tb_tag.text_frame.paragraphs[0]
    r_tag = p_tag.add_run()
    r_tag.text = tag.upper()
    r_tag.font.name = "Calibri"
    r_tag.font.size = Pt(11)
    r_tag.font.bold = True
    r_tag.font.color.rgb = TEAL

    tb_title = slide.shapes.add_textbox(Inches(0.6), Inches(0.58), Inches(12.1), Inches(0.6))
    tf = tb_title.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    r = p.add_run()
    r.text = title
    r.font.name = "Calibri"
    r.font.size = Pt(24)
    r.font.bold = True
    r.font.color.rgb = NAVY

    if subtitle:
        tb_sub = slide.shapes.add_textbox(Inches(0.6), Inches(1.12), Inches(12.1), Inches(0.38))
        p_s = tb_sub.text_frame.paragraphs[0]
        r_s = p_s.add_run()
        r_s.text = subtitle
        r_s.font.name = "Calibri"
        r_s.font.size = Pt(13)
        r_s.font.color.rgb = SLATE


def _add_footer(slide, page_num: int) -> None:
    tb = slide.shapes.add_textbox(Inches(0.6), Inches(7.05), Inches(12.1), Inches(0.3))
    p = tb.text_frame.paragraphs[0]
    p.alignment = PP_ALIGN.RIGHT
    r = p.add_run()
    r.text = f"UAS Presentasi Data & Storytelling | Arfi Adi Nugroho (3324600019) | Slide {page_num}/9"
    r.font.name = "Calibri"
    r.font.size = Pt(9.5)
    r.font.color.rgb = MUTED


def _add_card(slide, left, top, width, height, title: str, body: str, accent: RGBColor = BLUE) -> None:
    shape = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(left), Inches(top), Inches(width), Inches(height))
    shape.fill.solid()
    shape.fill.fore_color.rgb = WHITE
    shape.line.color.rgb = BORDER
    shape.line.width = Pt(1)

    bar = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(left), Inches(top), Inches(0.09), Inches(height))
    bar.fill.solid()
    bar.fill.fore_color.rgb = accent
    bar.line.fill.background()

    tb = slide.shapes.add_textbox(Inches(left + 0.22), Inches(top + 0.14), Inches(width - 0.34), Inches(height - 0.24))
    tf = tb.text_frame
    tf.word_wrap = True
    p1 = tf.paragraphs[0]
    r1 = p1.add_run()
    r1.text = title
    r1.font.name = "Calibri"
    r1.font.size = Pt(13.5)
    r1.font.bold = True
    r1.font.color.rgb = accent

    p2 = tf.add_paragraph()
    p2.space_before = Pt(5)
    r2 = p2.add_run()
    r2.text = body
    r2.font.name = "Calibri"
    r2.font.size = Pt(11.5)
    r2.font.color.rgb = SLATE


def _add_notes(slide, notes_text: str) -> None:
    slide.notes_slide.notes_text_frame.text = notes_text


def _add_pic(slide, fig_name: str, left, top, width) -> None:
    path = os.path.join(FIG_DIR, fig_name)
    if os.path.exists(path):
        slide.shapes.add_picture(path, Inches(left), Inches(top), width=Inches(width))


def build_pptx() -> str:
    prs = Presentation()
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)
    blank = prs.slide_layouts[6]

    # --- SLIDE 1: SAMPUL ---
    s1 = prs.slides.add_slide(blank)
    _set_bg(s1, NAVY)
    accent_bar = s1.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.8), Inches(1.4), Inches(1.2), Inches(0.08))
    accent_bar.fill.solid()
    accent_bar.fill.fore_color.rgb = RGBColor(45, 212, 191)
    accent_bar.line.fill.background()

    tb1 = s1.shapes.add_textbox(Inches(0.8), Inches(1.7), Inches(11.6), Inches(2.4))
    tf1 = tb1.text_frame
    tf1.word_wrap = True
    p = tf1.paragraphs[0]
    r = p.add_run()
    r.text = "Mengubah Data Pelanggan Menjadi Strategi Profit\nBerbasis Cerita Data & Validasi Inferensia"
    r.font.name = "Calibri"
    r.font.size = Pt(34)
    r.font.bold = True
    r.font.color.rgb = WHITE

    p2 = tf1.add_paragraph()
    p2.space_before = Pt(14)
    r2 = p2.add_run()
    r2.text = "Evaluasi Dashboard Penugasan 2 → Perbaikan Sub-CPMK.4 & Sub-CPMK.5 (Studi Kasus Segmentasi Pelanggan)"
    r2.font.name = "Calibri"
    r2.font.size = Pt(16)
    r2.font.color.rgb = RGBColor(148, 163, 184)

    tb_meta = s1.shapes.add_textbox(Inches(0.8), Inches(4.7), Inches(11.6), Inches(1.8))
    tfm = tb_meta.text_frame
    tfm.word_wrap = True
    pm = tfm.paragraphs[0]
    rm = pm.add_run()
    rm.text = (
        "Arfi Adi Nugroho  |  NRP 3324600019  |  3 STr Sains Data Terapan A\n"
        "Mata Kuliah: Presentasi Data dan Storytelling  |  Dosen: Fitrah Maharani Humaira, S.Si., M.Kom.\n"
        "Politeknik Elektronika Negeri Surabaya (PENS) — Tahun Akademik 2026/2027"
    )
    rm.font.name = "Calibri"
    rm.font.size = Pt(13)
    rm.font.color.rgb = RGBColor(203, 213, 225)
    _add_notes(s1, "00:00–00:20 — Salam pembuka, perkenalan nama, NRP 3324600019, dan topik UAS.")

    # --- SLIDE 2: AWAL CERITA (BIG IDEA) ---
    s2 = prs.slides.add_slide(blank)
    _set_bg(s2)
    _add_header(
        s2,
        "Bagian 1 — Awal Cerita (Konteks & Paradoks Bisnis)",
        "32,4% Pelanggan Menguasai 68,3% Revenue — Saatnya Stop Diskon Merata",
        "Audiens: Manajemen Pemasaran & Tim CRM | Tindakan: Proteksi margin VIP (C1 & C2) dan pangkas subsidi massal (C0)",
    )
    _add_pic(s2, "fig1_populasi_vs_revenue.png", 0.6, 1.65, 7.6)
    _add_card(s2, 8.45, 1.70, 4.3, 1.50, "Mesin Profit (C1 & C2)", "717 pelanggan (32,4% populasi) menyumbang $917.114 (68,3% total revenue).", TEAL)
    _add_card(s2, 8.45, 3.38, 4.3, 1.50, "Mass Market Tidak Efisien (C0)", "1.016 pelanggan (45,9% populasi) hanya menyumbang $102.581 (7,6% revenue).", ORANGE)
    _add_card(s2, 8.45, 5.06, 4.3, 1.50, "Pemburu Diskon (C3)", "480 pelanggan (21,7% populasi) menyumbang $323.647 (24,1% revenue) lewat promo.", BLUE)
    _add_footer(s2, 2)
    _add_notes(s2, "00:20–00:45 — Jelaskan paradoks bisnis: 32,4% pelanggan menghasilkan 68,3% pendapatan, sementara 45,9% hanya 7,6%.")

    # --- SLIDE 3: DATA & METODOLOGI ---
    s3 = prs.slides.add_slide(blank)
    _set_bg(s3)
    _add_header(
        s3,
        "Bagian 2 — Data & Metodologi Pemodelan",
        "Parity Pembersihan Data (2.240 → 2.213 Valid) & Pipeline K-Means",
        "Menyelaraskan pembersihan outlier dashboard agar identik dengan notebook training",
    )
    _add_card(s3, 0.6, 1.68, 4.2, 1.55, "Audit Data Cleaning", "2.240 mentah → hapus 24 missing Income → hapus 3 outlier ekstrem (Income $666.666 & usia >114 th) → 2.213 valid.", ORANGE)
    _add_card(s3, 0.6, 3.40, 4.2, 1.55, "Model Champion (Skenario B)", "21 fitur perilaku & demografi → RobustScaler → PCA (2 komponen) → K-Means (K = 4).", BLUE)
    _add_card(s3, 0.6, 5.12, 4.2, 1.55, "Evaluasi Klaster", "Silhouette Score = 0,5012 | Davies-Bouldin Index = 0,7714 | Total Revenue = $1.343.342.", TEAL)
    _add_pic(s3, "fig4_income_spent_boxplot.png", 5.0, 1.75, 7.7)
    _add_footer(s3, 3)
    _add_notes(s3, "00:45–01:25 — Tekankan penghapusan 3 outlier ekstrem agar boxplot pendapatan tidak terdistorsi.")

    # --- SLIDE 4: EVALUASI PENUGASAN 2 -> UAS ---
    s4 = prs.slides.add_slide(blank)
    _set_bg(s4)
    _add_header(
        s4,
        "Bagian 3 — Evaluasi Sub-CPMK.4 (Penugasan 2 → UAS)",
        "Perbaikan 4 Prinsip Desain: Dari SWD Bab 1–2 ke Audit Menyeluruh",
        "Memperbaiki cacat fakta, aksesibilitas kontras, tata letak, dan fokus perhatian pada dashboard Penugasan 2",
    )
    _add_card(
        s4, 0.6, 1.72, 5.95, 2.35,
        "1. Acceptance (Kredibilitas) — Koreksi Cacat Kritis",
        "• Banner Penugasan 2 keliru menulis '>80%' revenue (aktual: 68,27%). Kini dihitung dinamis dari data.\n"
        "• Filter outlier disamakan (N = 2.213) sehingga boxplot bebas anomali $666.666.\n"
        "• KPI Tab 1 di-upgrade ke 4 KPI Hybrid (Skala + Leading Risk + Counter-Metric); uji inferensia dipisah ke Laporan/PPT agar dashboard fokus pada keputusan bisnis; ditambah 4 Preset Profil pada Pemetaan Segmen.",
        ORANGE,
    )
    _add_card(
        s4, 6.78, 1.72, 5.95, 2.35,
        "2. Affordances (Keterarahan Perhatian)",
        "• Strategic color highlighting (aksen fokus C1 & C2 vs muted slate) + kontrol Sorot Segmen.\n"
        "• Seluruh judul diubah menjadi action titles; nama tipe chart dihapus dari judul.\n"
        "• Gridlines/axis redundan dibersihkan; Income Boxplot menyorot klaster aktif.",
        TEAL,
    )
    _add_card(
        s4, 0.6, 4.28, 5.95, 2.35,
        "3. Accessibility (Keterbacaan & Inklusif)",
        "• Dual-Theme Toggle (Mode Gelap & Terang) dengan rasio kontras >= WCAG AA.\n"
        "• Palet colorblind-safe (Okabe-Ito inspired) & font minimal 11px.\n"
        "• Nama kolom mentah Python (MntWines, Kidhome) diganti Bahasa Indonesia; histogram usia memakai persentase + garis median.",
        BLUE,
    )
    _add_card(
        s4, 6.78, 4.28, 5.95, 2.35,
        "4. Aesthetics (Harmoni & Kelengkapan)",
        "• Tinggi dan margin antar grafik dalam satu baris diseragamkan.\n"
        "• Heatmap dikelompokkan tematik agar mudah dipindai.\n"
        "• Kartu strategi memakai layout responsif tanpa pemotongan teks; arsitektur dirampingkan menjadi 4 tab tanpa tumpang-tindih.",
        AMBER,
    )
    _add_footer(s4, 4)
    _add_notes(s4, "01:25–02:15 — Jelaskan secara jujur koreksi angka >80% menjadi 68,27% dan 4 prinsip desain Sub-CPMK.4.")

    # --- SLIDE 5: TENGAH CERITA — INFERENSIA ---
    s5 = prs.slides.add_slide(blank)
    _set_bg(s5)
    _add_header(
        s5,
        "Bagian 4 — Tengah Cerita: Validasi Inferensia",
        "Uji Kruskal-Wallis: Belanja Memisahkan Tajam, Recency Seragam (p = 0,956)",
        "14/14 fitur gagal normalitas (Shapiro-Wilk p < 0,001) → Uji Non-Parametrik Kruskal-Wallis & Post-Hoc Holm-Bonferroni",
    )
    _add_pic(s5, "fig3_effect_size_kruskal.png", 0.6, 1.65, 7.6)
    _add_card(s5, 8.45, 1.72, 4.3, 1.55, "Validasi Eksternal Sangat Kuat", "Total_Spent (ε² = 0,788) & Total_Purchases (ε² = 0,729) di luar fitur PCA berbeda signifikan di seluruh klaster (p < 0,001).", TEAL)
    _add_card(s5, 8.45, 3.44, 4.3, 1.65, "Temuan Kritis: Recency (p = 0,956)", "Jeda belanja (~49 hari) seragam di semua segmen (H = 0,32). Pelanggan VIP C1 & C2 sama rentannya menjadi pasif (dormant)!", ORANGE)
    _add_card(s5, 8.45, 5.26, 4.3, 1.35, "Catatan Epistemik", "Menunjukkan asosiasi statistik & separabilitas antar-segmen, bukan hubungan sebab-akibat.", BLUE)
    _add_footer(s5, 5)
    _add_notes(s5, "02:15–03:00 — Sorot temuan besar ε² pada Total_Spent dan temuan non-signifikan Recency p=0,956.")

    # --- SLIDE 6: PARADOKS SPEARMAN & CHI-SQUARE ---
    s6 = prs.slides.add_slide(blank)
    _set_bg(s6)
    _add_header(
        s6,
        "Bagian 4 — Tengah Cerita: Paradoks Perilaku & Kategorik",
        "Kunjungan Web Tinggi ≠ Belanja Besar; Diskon Tidak Naikkan Pengeluaran",
        "Korelasi Rank Spearman & Uji Chi-Square (Cramér's V + simulasi Monte Carlo untuk Complain)",
    )
    _add_pic(s6, "fig5_spearman_paradox.png", 0.6, 1.72, 7.8)
    _add_card(s6, 8.6, 1.75, 4.15, 1.50, "Paradoks Web (ρ = -0,476)", "Kunjungan web tinggi didominasi C0 yang melakukan window-shopping tanpa konversi tinggi (p < 0,001).", ORANGE)
    _add_card(s6, 8.6, 3.42, 4.15, 1.50, "Paradoks Diskon (ρ = -0,015, ns)", "Frekuensi transaksi deals tidak berasosiasi signifikan dengan kenaikan total belanja (p = 0,477).", BLUE)
    _add_card(s6, 8.6, 5.09, 4.15, 1.55, "Asosiasi Kategorik (Chi-Square)", "Total_Children signifikan kuat (V = 0,348); Education moderat (V = 0,144); Living_With & Complain tidak signifikan.", TEAL)
    _add_footer(s6, 6)
    _add_notes(s6, "03:00–03:45 — Jelaskan mengapa memperbanyak iklan kunjungan web atau diskon umum tidak efektif.")

    # --- SLIDE 7: CUE LIVE DEMO ---
    s7 = prs.slides.add_slide(blank)
    _set_bg(s7, NAVY)
    _add_header(s7, "Bagian 5 — Demonstrasi Langsung (~4 Menit)", "Live Demo Dashboard Interaktif 4 Tab (Streamlit)", "")
    for t in s7.shapes:
        if t.has_text_frame:
            for p in t.text_frame.paragraphs:
                for r in p.runs:
                    if r.font.color.rgb == NAVY:
                        r.font.color.rgb = WHITE
                    elif r.font.color.rgb == SLATE:
                        r.font.color.rgb = RGBColor(203, 213, 225)

    demo_steps = [
        ("Tab 1: Ringkasan Eksekutif (Makro & KPI)", "Tunjukkan Dual-Theme Toggle (Terang ↔ Gelap), 4 KPI Hybrid (68,3% rev, 55,6% VIP pasif), radio Sorot Fokus Segmen, dan 3 grafik makro reaktif.", TEAL),
        ("Tab 2: Profil Segmen (Perilaku, Produk & Demografi)", "Heatmap berlabel Indonesia + Komposisi Produk, lalu pilih C2 Sultan → tunjukkan histogram usia persentase & Income Boxplot bebas outlier.", BLUE),
        ("Tab 3: Rekomendasi Strategis (Prioritas & Playbook)", "Matriks prioritas alokasi anggaran & KPI target, serta playbook retensi (mitigasi dormancy Recency > 45 hari pada C1 & C2).", AMBER),
        ("Tab 4: Pemetaan Segmen (Operasional)", "Uji 1-klik Preset C2 Sultan pada Pemetaan Segmen berbasis centroid terdekat (RobustScaler → PCA → KMeans) beserta plot posisi pelanggan baru.", ORANGE),
    ]
    y_pos = 1.65
    for title_s, desc_s, col_s in demo_steps:
        _add_card(s7, 0.8, y_pos, 11.7, 1.15, title_s, desc_s, col_s)
        y_pos += 1.32
    _add_footer(s7, 7)
    _add_notes(s7, "03:45–07:40 — Beralih ke jendela browser Streamlit untuk demo langsung ke-4 tab bisnis.")

    # --- SLIDE 8: AKHIR CERITA — PETA AKSI ---
    s8 = prs.slides.add_slide(blank)
    _set_bg(s8)
    _add_header(
        s8,
        "Bagian 6 — Akhir Cerita (Rekomendasi Strategis)",
        "Tiga Pilar Alokasi Fokus Bisnis Berbasis Bukti Data",
        "Menjaga mesin profit, memutar inventaris secara terarah, dan menekan biaya akuisisi tidak produktif",
    )
    _add_card(
        s8, 0.6, 1.85, 3.85, 4.5,
        "1. Lindungi Mesin Profit\n(C1 & C2 — 68,3% Revenue)",
        "• Layanan personal in-store & katalog eksklusif tanpa diskon umum.\n"
        "• Paket bundling Wine + Daging.\n"
        "• Pemicu re-engagement proaktif saat Recency > 45 hari (mitigasi dormancy).",
        TEAL,
    )
    _add_card(
        s8, 4.74, 1.85, 3.85, 4.5,
        "2. Optimalkan Volume\n(C3 — 24,1% Revenue)",
        "• Kupon terkurasi untuk produk berputar cepat (manfaatkan 4,34x transaksi deals).\n"
        "• Paket hemat keluarga dengan anak remaja.\n"
        "• Program poin loyalitas berbasis website.",
        BLUE,
    )
    _add_card(
        s8, 8.88, 1.85, 3.85, 4.5,
        "3. Efisiensi Biaya Akuisisi\n(C0 — 45,9% Populasi, 7,6% Rev)",
        "• Pangkas iklan berbayar mahal karena kunjungan web tinggi tidak menghasilkan belanja.\n"
        "• Gunakan otomatisasi email berbiaya rendah.\n"
        "• Tawarkan produk esensial untuk memicu transaksi perdana.",
        ORANGE,
    )
    _add_footer(s8, 8)
    _add_notes(s8, "07:40–08:10 — Rangkum tiga pilar rekomendasi bisnis untuk manajemen.")

    # --- SLIDE 9: PENUTUP ---
    s9 = prs.slides.add_slide(blank)
    _set_bg(s9)
    _add_header(
        s9,
        "Penutup & Tautan Deliverables",
        "Terima Kasih — Ringkasan Tautan & Teknologi",
        "Seluruh analisis inferensia, perbaikan visualisasi, dan dokumentasi tersedia di repositori proyek",
    )
    _add_card(
        s9, 0.6, 1.85, 6.0, 4.2,
        "Evolusi Dashboard Streamlit",
        "• v1 Awal (main): https://absd-customer-seg.streamlit.app/\n\n"
        "• v2 Penugasan 2: https://customer-seg-after.streamlit.app/\n\n"
        "• v3 UAS Final: Branch feat/uas-final-refactor (4-Tab Bisnis Dual-Theme + Hybrid KPI)",
        TEAL,
    )
    _add_card(
        s9, 6.8, 1.85, 5.9, 4.2,
        "Tech Stack & Reproduksibilitas",
        "• Bahasa & UI: Python 3.13, Streamlit, Plotly, Matplotlib\n\n"
        "• Pemodelan: Scikit-Learn (RobustScaler, PCA, K-Means)\n\n"
        "• Statistik Inferensia: SciPy (Shapiro-Wilk, Levene, Kruskal-Wallis, Mann-Whitney U, Chi-Square, Spearman)\n\n"
        "• Dokumen & Deck: python-docx & python-pptx",
        BLUE,
    )
    _add_footer(s9, 9)
    _add_notes(s9, "08:10–08:30 — Tutup presentasi dengan tautan dashboard dan salam penutup.")

    prs.save(PPTX_PATH)
    return PPTX_PATH


if __name__ == "__main__":
    out = build_pptx()
    print("PPTX generated:", out)
