"""
generate_report_docx.py — Generator Laporan Akademik UAS PENS (.docx).

Menerapkan tata letak standar akademik PENS (kertas A4, margin 3 cm kiri / 2,54 cm
atas-kanan-bawah, Times New Roman 12 pt, spasi 1,5, rata kiri-kanan, nomor halaman
otomatis, tabel bergaya booktabs tanpa garis vertikal) dan mengisi seluruh angka
secara terverifikasi dari docs/uas/outputs/*.csv serta figur 300-DPI.
"""

import os
from typing import List, Tuple

import pandas as pd
from docx import Document
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import nsdecls, qn
from docx.shared import Cm, Inches, Mm, Pt, RGBColor

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
OUT_DIR = os.path.join(BASE_DIR, "outputs")
FIG_DIR = os.path.join(BASE_DIR, "figures")
DOCX_PATH = os.path.join(BASE_DIR, "Laporan_UAS_Presentasi_Data.docx")
FALLBACK_DOCX_PATH = os.path.join(BASE_DIR, "Laporan_UAS_Presentasi_Data_Final.docx")

INK_BLACK = RGBColor(17, 24, 39)
BODY_INK = RGBColor(31, 41, 55)
MUTED_INK = RGBColor(75, 85, 99)


def _configure_styles(doc: Document) -> None:
    """Mengatur gaya baku Times New Roman untuk seluruh dokumen."""
    normal = doc.styles["Normal"]
    normal.font.name = "Times New Roman"
    normal.font.size = Pt(12)
    normal.font.color.rgb = BODY_INK
    rPr = normal.element.get_or_add_rPr()
    rFonts = rPr.find(qn("w:rFonts"))
    if rFonts is None:
        rFonts = OxmlElement("w:rFonts")
        rPr.append(rFonts)
    for attr in ("w:ascii", "w:hAnsi", "w:cs", "w:eastAsia"):
        rFonts.set(qn(attr), "Times New Roman")


def _configure_page_and_headers(doc: Document) -> None:
    """Mengonfigurasi kertas A4, margin akademik PENS, header berjalan, dan nomor halaman."""
    sec = doc.sections[0]
    sec.page_width = Mm(210)
    sec.page_height = Mm(297)
    sec.top_margin = Cm(2.54)
    sec.bottom_margin = Cm(2.54)
    sec.left_margin = Cm(3.0)
    sec.right_margin = Cm(2.54)
    sec.different_first_page_header_footer = True

    # Running header halaman isi
    hdr_p = sec.header.paragraphs[0]
    hdr_p.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    r_hdr = hdr_p.add_run("Laporan UAS — Presentasi Data dan Storytelling (3324600019)")
    r_hdr.font.name = "Times New Roman"
    r_hdr.font.size = Pt(9.5)
    r_hdr.font.italic = True
    r_hdr.font.color.rgb = MUTED_INK

    # Page number field (WORD XML w:fldSimple PAGE) pada footer
    ftr_p = sec.footer.paragraphs[0]
    ftr_p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r_pre = ftr_p.add_run("Halaman ")
    r_pre.font.name = "Times New Roman"
    r_pre.font.size = Pt(10)
    r_pre.font.color.rgb = MUTED_INK

    fld = parse_xml(
        f'<w:fldSimple {nsdecls("w")} w:instr="PAGE">'
        '<w:r><w:rPr><w:rFonts w:ascii="Times New Roman" w:hAnsi="Times New Roman"/>'
        '<w:sz w:val="20"/><w:color w:val="4B5563"/></w:rPr><w:t>1</w:t></w:r>'
        "</w:fldSimple>"
    )
    ftr_p._p.append(fld)


def _add_chapter_title(doc: Document, bab_label: str, title: str, page_break_before: bool = True) -> None:
    """Menambahkan judul bab rata tengah bergaya skripsi/laporan resmi PENS."""
    if page_break_before:
        doc.add_page_break()
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(14)
    p.paragraph_format.line_spacing = 1.25
    p.paragraph_format.keep_with_next = True
    r = p.add_run(f"{bab_label}\n{title}".upper())
    r.bold = True
    r.font.name = "Times New Roman"
    r.font.size = Pt(14)
    r.font.color.rgb = INK_BLACK


def _add_subheading(doc: Document, title: str) -> None:
    """Menambahkan subbab level 2 (12 pt bold, spasi rapat ke paragraf berikut)."""
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.LEFT
    p.paragraph_format.space_before = Pt(12)
    p.paragraph_format.space_after = Pt(4)
    p.paragraph_format.keep_with_next = True
    r = p.add_run(title)
    r.bold = True
    r.font.name = "Times New Roman"
    r.font.size = Pt(12)
    r.font.color.rgb = INK_BLACK


def _add_body_para(doc: Document, segments: List[Tuple[str, bool, bool]], space_after: float = 6.0) -> None:
    """Menambahkan paragraf isi rata kiri-kanan dengan dukungan bold/italic per segmen."""
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(space_after)
    p.paragraph_format.line_spacing = 1.5
    for text, is_bold, is_italic in segments:
        r = p.add_run(text)
        r.bold = is_bold
        r.italic = is_italic
        r.font.name = "Times New Roman"
        r.font.size = Pt(12)
        r.font.color.rgb = BODY_INK


def _add_prose(doc: Document, text: str) -> None:
    """Shortcut paragraf teks polos berformat akademik."""
    _add_body_para(doc, [(text, False, False)])


def _add_academic_quote(doc: Document, label: str, body: str) -> None:
    """Blok kutipan berbatas garis kiri tipis untuk gagasan utama atau bingkai catatan."""
    tbl = doc.add_table(rows=1, cols=1)
    tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    tbl.autofit = False
    tbl.columns[0].width = Cm(15.4)
    cell = tbl.cell(0, 0)
    cell.width = Cm(15.4)

    tcPr = cell._tc.get_or_add_tcPr()
    tcBorders = parse_xml(
        f'<w:tcBorders {nsdecls("w")}>'
        '<w:top w:val="none"/>'
        '<w:left w:val="single" w:sz="18" w:space="0" w:color="374151"/>'
        '<w:bottom w:val="none"/>'
        '<w:right w:val="none"/>'
        "</w:tcBorders>"
    )
    tcPr.append(tcBorders)
    tcPr.append(parse_xml(f'<w:shd {nsdecls("w")} w:fill="F9FAFB"/>'))
    tcPr.append(
        parse_xml(
            f'<w:tcMar {nsdecls("w")}>'
            '<w:top w:w="120" w:type="dxa"/><w:bottom w:w="120" w:type="dxa"/>'
            '<w:left w:w="180" w:type="dxa"/><w:right w:w="160" w:type="dxa"/>'
            "</w:tcMar>"
        )
    )

    p = cell.paragraphs[0]
    p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p.paragraph_format.line_spacing = 1.35
    p.paragraph_format.space_after = Pt(0)
    r_lbl = p.add_run(label + "\n")
    r_lbl.bold = True
    r_lbl.font.name = "Times New Roman"
    r_lbl.font.size = Pt(11)
    r_lbl.font.color.rgb = INK_BLACK
    r_b = p.add_run(body)
    r_b.font.name = "Times New Roman"
    r_b.font.size = Pt(11)
    r_b.font.color.rgb = BODY_INK

    sp = doc.add_paragraph()
    sp.paragraph_format.space_before = Pt(0)
    sp.paragraph_format.space_after = Pt(4)


def _add_screenshot_frame(doc: Document, title: str, instruction: str) -> None:
    """Bingkai kotak berbatas tipis untuk penempatan tangkapan layar dashboard."""
    tbl = doc.add_table(rows=1, cols=1)
    tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    tbl.autofit = False
    tbl.columns[0].width = Cm(15.4)
    cell = tbl.cell(0, 0)
    cell.width = Cm(15.4)
    tcPr = cell._tc.get_or_add_tcPr()
    tcPr.append(
        parse_xml(
            f'<w:tcBorders {nsdecls("w")}>'
            '<w:top w:val="dashed" w:sz="6" w:space="0" w:color="6B7280"/>'
            '<w:left w:val="dashed" w:sz="6" w:space="0" w:color="6B7280"/>'
            '<w:bottom w:val="dashed" w:sz="6" w:space="0" w:color="6B7280"/>'
            '<w:right w:val="dashed" w:sz="6" w:space="0" w:color="6B7280"/>'
            "</w:tcBorders>"
        )
    )
    tcPr.append(
        parse_xml(
            f'<w:tcMar {nsdecls("w")}>'
            '<w:top w:w="180" w:type="dxa"/><w:bottom w:w="180" w:type="dxa"/>'
            '<w:left w:w="180" w:type="dxa"/><w:right w:w="180" w:type="dxa"/>'
            "</w:tcMar>"
        )
    )
    p = cell.paragraphs[0]
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.line_spacing = 1.35
    r1 = p.add_run(title + "\n")
    r1.bold = True
    r1.font.name = "Times New Roman"
    r1.font.size = Pt(10.5)
    r1.font.color.rgb = INK_BLACK
    r2 = p.add_run(instruction)
    r2.italic = True
    r2.font.name = "Times New Roman"
    r2.font.size = Pt(10)
    r2.font.color.rgb = MUTED_INK

    sp = doc.add_paragraph()
    sp.paragraph_format.space_before = Pt(0)
    sp.paragraph_format.space_after = Pt(6)


def _set_cell_booktabs_borders(cell, top_sz: int = 0, bottom_sz: int = 0, top_color: str = "111827", bottom_color: str = "111827") -> None:
    """Menerapkan batas horizontal bergaya booktabs tanpa garis vertikal."""
    tcPr = cell._tc.get_or_add_tcPr()
    top_xml = f'<w:top w:val="single" w:sz="{top_sz}" w:space="0" w:color="{top_color}"/>' if top_sz else '<w:top w:val="none"/>'
    bot_xml = f'<w:bottom w:val="single" w:sz="{bottom_sz}" w:space="0" w:color="{bottom_color}"/>' if bottom_sz else '<w:bottom w:val="none"/>'
    tcPr.append(
        parse_xml(
            f'<w:tcBorders {nsdecls("w")}>'
            f"{top_xml}"
            '<w:left w:val="none"/>'
            f"{bot_xml}"
            '<w:right w:val="none"/>'
            "</w:tcBorders>"
        )
    )
    tcPr.append(
        parse_xml(
            f'<w:tcMar {nsdecls("w")}>'
            '<w:top w:w="80" w:type="dxa"/><w:bottom w:w="80" w:type="dxa"/>'
            '<w:left w:w="90" w:type="dxa"/><w:right w:w="90" w:type="dxa"/>'
            "</w:tcMar>"
        )
    )


def _add_booktabs_table(
    doc: Document,
    caption_prefix: str,
    caption_title: str,
    headers: List[str],
    rows: List[List[str]],
    col_widths_cm: List[float],
    bold_last_or_indices: Tuple[int, ...] = (),
) -> None:
    """Membuat tabel akademik dengan judul tabel di atas dan batas horizontal saja."""
    p_cap = doc.add_paragraph()
    p_cap.alignment = WD_ALIGN_PARAGRAPH.LEFT
    p_cap.paragraph_format.space_before = Pt(8)
    p_cap.paragraph_format.space_after = Pt(4)
    p_cap.paragraph_format.keep_with_next = True
    r_pre = p_cap.add_run(caption_prefix + " ")
    r_pre.bold = True
    r_pre.font.name = "Times New Roman"
    r_pre.font.size = Pt(10.5)
    r_pre.font.color.rgb = INK_BLACK
    r_tit = p_cap.add_run(caption_title)
    r_tit.font.name = "Times New Roman"
    r_tit.font.size = Pt(10.5)
    r_tit.font.color.rgb = BODY_INK

    tbl = doc.add_table(rows=len(rows) + 1, cols=len(headers))
    tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    tbl.autofit = False

    # Header row
    trPr = tbl.rows[0]._tr.get_or_add_trPr()
    trPr.append(parse_xml(f'<w:tblHeader {nsdecls("w")}/>'))
    trPr.append(parse_xml(f'<w:cantSplit {nsdecls("w")}/>'))

    for idx, h in enumerate(headers):
        cell = tbl.rows[0].cells[idx]
        cell.width = Cm(col_widths_cm[idx])
        _set_cell_booktabs_borders(cell, top_sz=12, bottom_sz=8, top_color="111827", bottom_color="111827")
        cell._tc.get_or_add_tcPr().append(parse_xml(f'<w:shd {nsdecls("w")} w:fill="F3F4F6"/>'))
        p = cell.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.LEFT
        p.paragraph_format.line_spacing = 1.15
        p.paragraph_format.space_after = Pt(0)
        r = p.add_run(h)
        r.bold = True
        r.font.name = "Times New Roman"
        r.font.size = Pt(9.5)
        r.font.color.rgb = INK_BLACK

    n_rows = len(rows)
    for r_idx, row_vals in enumerate(rows):
        tbl.rows[r_idx + 1]._tr.get_or_add_trPr().append(parse_xml(f'<w:cantSplit {nsdecls("w")}/>'))
        is_last = r_idx == n_rows - 1
        bot_sz = 12 if is_last else 4
        bot_col = "111827" if is_last else "D1D5DB"
        row_bold = r_idx in bold_last_or_indices
        for c_idx, val in enumerate(row_vals):
            cell = tbl.rows[r_idx + 1].cells[c_idx]
            cell.width = Cm(col_widths_cm[c_idx])
            _set_cell_booktabs_borders(cell, top_sz=0, bottom_sz=bot_sz, bottom_color=bot_col)
            p = cell.paragraphs[0]
            p.alignment = WD_ALIGN_PARAGRAPH.LEFT
            p.paragraph_format.line_spacing = 1.15
            p.paragraph_format.space_after = Pt(0)
            r = p.add_run(str(val))
            r.bold = row_bold
            r.font.name = "Times New Roman"
            r.font.size = Pt(9.2)
            r.font.color.rgb = BODY_INK

    sp = doc.add_paragraph()
    sp.paragraph_format.space_before = Pt(0)
    sp.paragraph_format.space_after = Pt(6)


def _add_figure(doc: Document, fig_name: str, caption_prefix: str, caption_body: str, width_cm: float = 14.8) -> None:
    """Menyematkan gambar 300-DPI rata tengah dengan keterangan gambar di bawahnya."""
    path = os.path.join(FIG_DIR, fig_name)
    if not os.path.exists(path):
        return
    p_img = doc.add_paragraph()
    p_img.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_img.paragraph_format.space_before = Pt(8)
    p_img.paragraph_format.space_after = Pt(3)
    p_img.paragraph_format.keep_with_next = True
    p_img.add_run().add_picture(path, width=Cm(width_cm))

    p_cap = doc.add_paragraph()
    p_cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_cap.paragraph_format.space_before = Pt(0)
    p_cap.paragraph_format.space_after = Pt(10)
    r_pre = p_cap.add_run(caption_prefix + " ")
    r_pre.bold = True
    r_pre.font.name = "Times New Roman"
    r_pre.font.size = Pt(10)
    r_pre.font.color.rgb = INK_BLACK
    r_txt = p_cap.add_run(caption_body)
    r_txt.italic = True
    r_txt.font.name = "Times New Roman"
    r_txt.font.size = Pt(10)
    r_txt.font.color.rgb = MUTED_INK


def _fmt_p_id(p_val: float) -> str:
    if p_val < 0.001:
        return "< 0,001"
    return f"{p_val:.3f}".replace(".", ",")


def _fmt_num_id(val: float, decimals: int = 2) -> str:
    s = f"{val:,.{decimals}f}"
    return s.replace(",", "_").replace(".", ",").replace("_", ".")


def build_docx() -> str:
    cluster_df = pd.read_csv(os.path.join(OUT_DIR, "cluster_summary.csv"))
    kw_df = pd.read_csv(os.path.join(OUT_DIR, "kruskal_wallis_summary.csv"))
    chi_df = pd.read_csv(os.path.join(OUT_DIR, "chi_square_summary.csv"))
    sp_df = pd.read_csv(os.path.join(OUT_DIR, "spearman_summary.csv"))

    doc = Document()
    _configure_styles(doc)
    _configure_page_and_headers(doc)

    # =========================================================================
    # HALAMAN SAMPUL RESMI PENS
    # =========================================================================
    p_top = doc.add_paragraph()
    p_top.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_top.paragraph_format.space_before = Pt(24)
    p_top.paragraph_format.space_after = Pt(18)
    p_top.paragraph_format.line_spacing = 1.35
    r_top = p_top.add_run(
        "LAPORAN UJIAN AKHIR SEMESTER (UAS)\n"
        "MATA KULIAH PRESENTASI DATA DAN STORYTELLING"
    )
    r_top.bold = True
    r_top.font.name = "Times New Roman"
    r_top.font.size = Pt(14)
    r_top.font.color.rgb = INK_BLACK

    p_sub = doc.add_paragraph()
    p_sub.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_sub.paragraph_format.space_before = Pt(16)
    p_sub.paragraph_format.space_after = Pt(54)
    p_sub.paragraph_format.line_spacing = 1.4
    r_sub = p_sub.add_run(
        "EVALUASI VISUALISASI DASHBOARD, VALIDASI STATISTIK INFERENSIA,\n"
        "DAN STRUKTUR CERITA DATA PADA SEGMENTASI PELANGGAN RITEL"
    )
    r_sub.bold = True
    r_sub.font.name = "Times New Roman"
    r_sub.font.size = Pt(13)
    r_sub.font.color.rgb = INK_BLACK

    p_auth = doc.add_paragraph()
    p_auth.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_auth.paragraph_format.space_after = Pt(56)
    p_auth.paragraph_format.line_spacing = 1.5
    r_auth = p_auth.add_run(
        "Disusun oleh:\n"
        "Arfi Adi Nugroho\n"
        "NRP 3324600019\n"
        "Kelas 3 STr Sains Data Terapan A\n\n"
        "Dosen Pengampu:\n"
        "Fitrah Maharani Humaira, S.Si., M.Kom."
    )
    r_auth.font.name = "Times New Roman"
    r_auth.font.size = Pt(12)
    r_auth.font.color.rgb = BODY_INK

    p_inst = doc.add_paragraph()
    p_inst.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_inst.paragraph_format.line_spacing = 1.4
    r_inst = p_inst.add_run(
        "PROGRAM STUDI SAINS DATA TERAPAN\n"
        "DEPARTEMEN TEKNIK INFORMATIKA DAN KOMPUTER\n"
        "POLITEKNIK ELEKTRONIKA NEGERI SURABAYA\n"
        "TAHUN AKADEMIK 2026/2027"
    )
    r_inst.bold = True
    r_inst.font.name = "Times New Roman"
    r_inst.font.size = Pt(13)
    r_inst.font.color.rgb = INK_BLACK

    # =========================================================================
    # RINGKASAN EKSEKUTIF
    # =========================================================================
    _add_chapter_title(doc, "RINGKASAN EKSEKUTIF", "", page_break_before=True)
    _add_body_para(
        doc,
        [
            (
                "Alokasi anggaran pemasaran secara seragam pada seluruh basis pelanggan ritel mengakibatkan inefisiensi biaya akuisisi pada segmen berdaya beli rendah sekaligus melemahkan retensi pelanggan bernilai transaksi tinggi. "
                "Penelitian terapan ini mengevaluasi dan merancang ulang aplikasi visualisasi segmentasi pelanggan (",
                False,
                False,
            ),
            ("K-Means Clustering", False, True),
            (" dengan ", False, False),
            ("K = 4", False, False),
            (
                " berbasis 21 fitur perilaku dan demografi) agar memenuhi empat prinsip perancangan visual—",
                False,
                False,
            ),
            ("affordances, accessibility, aesthetics,", False, True),
            (" dan ", False, False),
            ("acceptance", False, True),
            (
                "—serta memvalidasi perbedaan antarklaster melalui pengujian inferensia non-parametrik pada ",
                False,
                False,
            ),
            ("N = 2.213", False, False),
            (" pelanggan valid. ", False, False),
            (
                "Hasil analisis menunjukkan bahwa 32,4% pelanggan pada Cluster 1 dan Cluster 2 menghasilkan 68,3% total pendapatan historis ($917.114 dari $1.343.342), namun variabel jeda belanja terakhir (",
                False,
                False,
            ),
            ("Recency", False, True),
            (
                ") tidak berbeda signifikan secara statistik antarklaster (Kruskal-Wallis ",
                False,
                False,
            ),
            ("H = 0,32; p = 0,956", False, False),
            (
                "), dengan 55,6% pelanggan bernilai tinggi memiliki jeda transaksi lebih dari 45 hari. "
                "Temuan tersebut mendasari pergeseran strategi promosi dari pemberian diskon umum menjadi program retensi proaktif berbasis batas waktu jeda bagi segmen bernilai tinggi serta pengendalian biaya akuisisi pada segmen penelusur web berbelanja rendah.",
                False,
                False,
            ),
        ],
    )

    # =========================================================================
    # BAB I — PENDAHULUAN (AWAL CERITA)
    # =========================================================================
    _add_chapter_title(doc, "BAB I", "PENDAHULUAN", page_break_before=True)

    _add_subheading(doc, "1.1 Latar Belakang")
    _add_prose(
        doc,
        "Perusahaan ritel berbasis saluran omnichannel sering menghadapi ketidaksesuaian antara alokasi anggaran promosi dan kontribusi pendapatan nyata tiap kelompok pelanggan. "
        "Pemberian potongan harga yang sama kepada seluruh basis pelanggan berpotensi mendorong pengeluaran pemasaran pada segmen yang hanya menelusuri katalog tanpa konversi belanja memadai, sembari mengurangi margin keuntungan dari pelanggan yang bersedia berbelanja pada harga normal.",
    )
    _add_prose(
        doc,
        "Pada Penugasan 2 sebelumnya, prototipe aplikasi dashboard segmentasi pelanggan telah diperbaiki menggunakan konsep dasar Storytelling with Data (SWD) Bab 1 dan Bab 2, yakni dengan mengganti grafik Treemap, Bubble Chart, dan Snake Plot menjadi Horizontal Bar Chart, Scatter Plot dua dimensi, serta Heatmap. "
        "Namun, audit lanjutan untuk Ujian Akhir Semester (UAS) mengungkap tiga celah mendasar: narasi utama sebelumnya keliru menyatakan bahwa klaster atas menguasai lebih dari 80% pendapatan padahal angka aktualnya adalah 68,27%, pemuat data aplikasi belum menyingkirkan tiga data pencilan ekstrem (outlier) yang sudah dibuang pada notebook pelatihan model, serta belum tersedia bukti uji inferensia untuk memverifikasi apakah perbedaan karakteristik antarsegmen bermakna secara statistik.",
    )

    _add_subheading(doc, "1.2 Konteks Audiens dan Gagasan Utama")
    _add_body_para(
        doc,
        [
            ("Penyusunan laporan dan penyempurnaan dashboard mengacu pada kerangka konteks komunikasi data ", False, False),
            ("Who, What,", False, True),
            (" dan ", False, False),
            ("How", False, True),
            (". Audiens utama (", False, False),
            ("Who", False, True),
            (
                ") adalah manajer pemasaran, tim pengelolaan retensi pelanggan (CRM), serta pengambil keputusan bisnis tingkat eksekutif. "
                "Tindakan yang diharapkan (",
                False,
                False,
            ),
            ("What", False, True),
            (
                ") mencakup pengalihan subsidi promosi massal menjadi program retensi eksklusif serta pemicu interaksi ulang sebelum pelanggan bernilai tinggi menjadi pasif (",
                False,
                False,
            ),
            ("dormant", False, True),
            ("). Bukti pendukung (", False, False),
            ("How", False, True),
            (
                ") disusun secara kronologis mengikuti alur cerita data Awal, Tengah, dan Akhir melalui integrasi model K-Means, uji statistik non-parametrik, serta dashboard interaktif empat tab.",
                False,
                False,
            ),
        ],
    )
    _add_academic_quote(
        doc,
        "Gagasan Utama (The Big Idea):",
        "Hanya 32,4% pelanggan (Cluster 1 Traditional Affluents dan Cluster 2 Absolute Sultans) yang menyumbang 68,3% total pendapatan historis ($917.114), sedangkan segmen terbesar Cluster 0 Budget-Conscious Browsers (45,9% populasi) hanya menghasilkan 7,6% pendapatan ($102.581); karena risiko pelanggan menjadi pasif tersebar merata di seluruh segmen, subsidi diskon massal harus dialihkan menjadi perlindungan margin dan pemantauan jeda belanja segmen bernilai tinggi.",
    )

    _add_subheading(doc, "1.3 Tujuan dan Ruang Lingkup")
    _add_prose(
        doc,
        "Laporan ini bertujuan mendokumentasikan secara terpadu: (1) audit kualitas data dan pemodelan segmentasi pelanggan pada populasi valid; (2) hasil analisis statistik inferensia beserta batasan metodologisnya; (3) evaluasi kritis dashboard Penugasan 2 berdasarkan prinsip affordances, accessibility, aesthetics, dan acceptance beserta implementasi perbaikannya; serta (4) rumusan rekomendasi strategis operasional dan kelengkapan luaran presentasi.",
    )

    # =========================================================================
    # BAB II — DATA DAN METODOLOGI
    # =========================================================================
    _add_chapter_title(doc, "BAB II", "DATA DAN METODOLOGI", page_break_before=True)

    _add_subheading(doc, "2.1 Sumber Data dan Tahapan Pembersihan")
    _add_body_para(
        doc,
        [
            (
                "Data penelitian bersumber dari catatan kampanye pemasaran pelanggan ritel (marketing_campaign.csv) yang awalnya terdiri atas 2.240 baris observasi dan 29 atribut demografis, pengeluaran produk, kanal transaksi, serta respons kampanye promosi. "
                "Tahap prapemrosesan menyelaraskan logika pembersihan pada aplikasi dashboard dengan sel pelatihan model pada ",
                False,
                False,
            ),
            ("notebook", False, True),
            (
                " agar seluruh metrik bisnis maupun inferensia dihitung pada himpunan data yang identik.",
                False,
                False,
            ),
        ],
    )
    _add_prose(
        doc,
        "Pertama, sebanyak 24 baris dengan nilai pendapatan tahunan (Income) kosong dihapus sehingga tersisa 2.216 observasi. "
        "Kedua, diterapkan penyaringan anomali ekstrem berupa dua observasi tahun lahir tidak wajar (ID 11004 dengan tahun lahir 1893 atau usia 121 tahun dan ID 1150 dengan tahun lahir 1899 atau usia 115 tahun) serta satu observasi pendapatan ekstrem (ID 9432 dengan pendapatan $666.666 tetapi total pengeluaran historis hanya $62). "
        "Setelah ketiga pencilan tersebut disingkirkan melalui syarat Year_Birth >= 1900 dan Income < 600.000, diperoleh populasi analisis valid sebanyak N = 2.213 pelanggan dengan total akumulasi belanja $1.343.342.",
    )

    _add_subheading(doc, "2.2 Arsitektur Segmentasi Pelanggan")
    _add_prose(
        doc,
        "Proses segmentasi menggunakan model juara Skenario B yang memadukan 21 fitur perilaku belanja (enam kategori produk: Wine, Daging, Buah, Ikan, Kudapan, dan Produk Gold), frekuensi transaksi pada tiga kanal (toko fisik, situs web, dan katalog), jumlah kunjungan web per bulan, transaksi diskon, total promosi yang diterima (Total_Promos), riwayat keluhan, lama bergabung, serta profil demografi. "
        "Seluruh fitur distandardisasi menggunakan RobustScaler guna meredam pengaruh kemencengan distribusi, direduksi dimensinya melalui Principal Component Analysis (PCA) menjadi dua komponen utama, lalu dikelompokkan dengan algoritma K-Means pada K = 4.",
    )
    _add_prose(
        doc,
        "Berdasarkan evaluasi internal klastering pada Skenario B, model mencapai Silhouette Score sebesar 0,5012 dan Davies-Bouldin Index sebesar 0,7714. "
        "Profil deskriptif keempat segmen yang dihasilkan disajikan pada Tabel 1, sedangkan perbandingan proporsi populasi terhadap kontribusi pendapatan digambarkan pada Gambar 1.",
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
            f"{int(r['Jumlah_Pelanggan']):,}".replace(",", ".") + f" ({r['Populasi_Pct']:.2f}%)".replace(".", ","),
            f"${int(r['Total_Revenue']):,}".replace(",", ".") + f" ({r['Revenue_Pct']:.2f}%)".replace(".", ","),
            "$" + _fmt_num_id(r["Mean_Spent"], 1),
            "$" + _fmt_num_id(r["Median_Spent"], 1),
            "$" + _fmt_num_id(r["Median_Income"], 0),
            f"{r['Mean_Purchases']:.1f}".replace(".", ",") + "x",
        ])
    _add_booktabs_table(
        doc,
        "Tabel 1.",
        "Ringkasan Profil Empat Segmen Pelanggan pada Populasi Valid (N = 2.213)",
        ["Segmen Pelanggan", "Populasi (%)", "Total Belanja (%)", "Rata-rata Belanja", "Median Belanja", "Median Pendapatan", "Rata-rata Transaksi"],
        c_rows,
        [4.1, 2.3, 2.5, 1.7, 1.6, 1.7, 1.5],
    )
    _add_figure(
        doc,
        "fig1_populasi_vs_revenue.png",
        "Gambar 1.",
        "Perbandingan porsi populasi terhadap kontribusi pendapatan tiap segmen pada N = 2.213 pelanggan valid.",
    )

    _add_subheading(doc, "2.3 Rancangan Analisis Statistik Inferensia")
    _add_prose(
        doc,
        "Pengujian inferensia dirancang dalam tiga tahap berurutan menggunakan pustaka SciPy pada tingkat signifikansi alfa = 0,05. "
        "Tahap pertama adalah uji prasyarat parametrik pada 14 fitur numerik melalui uji normalitas Shapiro-Wilk per klaster dan uji homogenitas varians Levene. "
        "Apabila salah satu asumsi dilanggar, pengujian beralih ke uji non-parametrik Kruskal-Wallis H disertai ukuran efek Epsilon-squared dan uji lanjut berpasangan Mann-Whitney U dengan koreksi Holm-Bonferroni untuk mengendalikan galat tipe I.",
    )
    _add_prose(
        doc,
        "Tahap kedua menguji asosiasi empat fitur kategorik terhadap keanggotaan klaster menggunakan Chi-Square Test of Independence dan ukuran asosiasi Cramér's V. "
        "Khusus fitur dengan sel frekuensi harapan kurang dari 5, nilai p diverifikasi ulang menggunakan simulasi Monte Carlo sebanyak 10.000 iterasi dengan seed tetap agar deterministik. "
        "Tahap ketiga mengevaluasi arah dan kekuatan hubungan monoton antarvariabel kunci menggunakan korelasi peringkat Spearman. "
        "Untuk menjaga objektivitas evaluasi terhadap isu post-selection inference akibat label klaster yang diturunkan dari 21 fitur PCA, variabel turunan di luar input PCA (Total_Spent, Total_Purchases, dan Total_Children) dipisahkan sebagai tolok ukur validasi eksternal.",
    )

    # =========================================================================
    # BAB III — HASIL ANALISIS INFERENSIA DAN PEMBAHASAN (TENGAH CERITA)
    # =========================================================================
    _add_chapter_title(doc, "BAB III", "HASIL ANALISIS INFERENSIA DAN PEMBAHASAN", page_break_before=True)

    _add_subheading(doc, "3.1 Hasil Uji Prasyarat Normalitas dan Homogenitas Varians")
    _add_prose(
        doc,
        "Pengujian Shapiro-Wilk pada masing-masing klaster menunjukkan bahwa seluruh 14 fitur numerik menyimpang jauh dari distribusi normal (seluruh nilai p_min < 10^-12). "
        "Sejalan dengan itu, uji Levene membuktikan bahwa 13 dari 14 fitur bersifat heteroskedastik (p < 0,05), antara lain Total_Spent (F = 339,42; p < 0,001) dan Income (F = 7,12; p < 0,001). "
        "Hanya variabel Recency yang memiliki varians homogen di keempat segmen (F = 0,30; p = 0,824). "
        "Pelanggaran asumsi normalitas dan homogenitas tersebut memberikan dasar metodologis yang kuat untuk memakai pendekatan non-parametrik Kruskal-Wallis serta penyajian statistik deskriptif berbasis median.",
    )

    _add_subheading(doc, "3.2 Uji Kruskal-Wallis dan Uji Lanjut Post-Hoc")
    _add_prose(
        doc,
        "Tabel 2 merangkum hasil uji Kruskal-Wallis H yang diurutkan menurut besar ukuran efek Epsilon-squared, sedangkan visualisasi perbandingan peringkat kekuatan pembedanya ditampilkan pada Gambar 2. "
        "Dua variabel validasi eksternal di luar pembentuk PCA—yakni Total_Spent (H = 1.744,48; p < 0,001; epsilon-squared = 0,788) dan Total_Purchases (H = 1.612,62; p < 0,001; epsilon-squared = 0,729)—mencapai kategori efek sangat besar. "
        "Besarnya pemisahan pada indikator luar model tersebut menegaskan bahwa pengelompokan K-Means tidak sekadar mereplikasi skala matematis PCA, melainkan benar-benar memisahkan kapasitas belanja serta keaktifan transaksi pelanggan.",
    )

    kw_rows = []
    for _, r in kw_df.iterrows():
        kw_rows.append([
            r["Label"],
            "Eksternal" if "Eksternal" in r["Tipe_Validasi"] else "Input PCA",
            _fmt_num_id(r["Kruskal_H"], 2),
            _fmt_p_id(r["p_value"]),
            _fmt_num_id(r["Epsilon_Sq"], 3),
            r["Kategori_Efek"],
        ])
    _add_booktabs_table(
        doc,
        "Tabel 2.",
        "Hasil Uji Kruskal-Wallis H dan Ukuran Efek Epsilon-Squared pada 14 Fitur Numerik (N = 2.213)",
        ["Fitur Numerik", "Peran Validasi", "Kruskal-Wallis H", "p-value", "Ukuran Efek (ε²)", "Kategori Efek"],
        kw_rows,
        [4.5, 2.3, 2.3, 1.8, 2.1, 2.4],
        bold_last_or_indices=(len(kw_rows) - 1,),
    )
    _add_figure(
        doc,
        "fig3_effect_size_kruskal.png",
        "Gambar 2.",
        "Peringkat ukuran efek Epsilon-squared antar-segmen yang memperlihatkan posisi non-signifikan pada variabel Recency.",
    )

    _add_prose(
        doc,
        "Temuan paling bernilai strategis terletak pada baris terbawah Tabel 2: variabel jeda belanja terakhir (Recency) menjadi satu-satunya fitur numerik yang tidak berbeda signifikan antarklaster (H = 0,32; p = 0,956; epsilon-squared = 0,000). "
        "Rata-rata jeda belanja terakhir di keempat klaster seragam di rentang 48,5 hingga 49,5 hari (C0: 49,1 hari; C1: 49,5 hari; C2: 48,9 hari; C3: 48,5 hari), dan uji lanjut Post-Hoc Mann-Whitney U menunjukkan 0 dari 6 pasangan klaster yang signifikan (seluruh p_adj = 1,000). "
        "Secara praktis, temuan ini mengindikasikan bahwa pelanggan bernilai tertinggi pada C1 dan C2 tidak kebal terhadap risiko berhenti bertransaksi; proporsi pelanggan C1 dan C2 yang telah melampaui jeda belanja 45 hari mencapai 55,6% (399 dari 717 pelanggan).",
    )
    _add_prose(
        doc,
        "Pada uji lanjut Mann-Whitney U berpasangan dengan koreksi Holm-Bonferroni, variabel Total_Spent dan Income menunjukkan perbedaan signifikan pada seluruh enam pasangan klaster (p_adj < 0,001). "
        "Sebaliknya, pada Total_Purchases, pasangan C1 vs C2 tidak berbeda secara statistik (p_adj = 0,212 dengan median transaksi 19 kali vs 20 kali). "
        "Fakta ini menjelaskan bahwa kedua segmen teratas tersebut sama-sama aktif berbelanja, tetapi C2 mampu membelanjakan nilai keranjang yang jauh lebih tinggi per kunjungan (median belanja total $1.495 vs $1.105). "
        "Sementara itu, pada kunjungan situs web per bulan (NumWebVisitsMonth), pasangan C0 vs C3 tidak berbeda signifikan (p_adj = 0,513; median sama-sama 7 kali per bulan), padahal konversi total belanja C3 hampir sepuluh kali lipat lebih tinggi dibanding C0 (median $590,5 vs $63,5).",
    )

    _add_subheading(doc, "3.3 Uji Asosiasi Kategorik dan Korelasi Peringkat Spearman")
    _add_prose(
        doc,
        "Pengujian asosiasi fitur kategorik terhadap segmen pelanggan disajikan pada Tabel 3. "
        "Jumlah tanggungan anak di rumah tangga (Total_Children), yang juga merupakan fitur eksternal di luar PCA, menunjukkan asosiasi kuat (chi-square = 802,49; df = 9; p < 0,001; Cramér's V = 0,348). "
        "Tingkat pendidikan memiliki asosiasi lemah hingga sedang (chi-square = 136,98; df = 12; p < 0,001; V = 0,144), sedangkan status pasangan hidup bersama tidak menunjukkan asosiasi bermakna (p = 0,519; V = 0,032). "
        "Pada riwayat keluhan pelanggan (Complain), ditemukan sel dengan frekuensi harapan minimal 2,28 (< 5), sehingga dilakukan verifikasi simulasi Monte Carlo 10.000 iterasi yang mengonfirmasi tidak adanya asosiasi signifikan (p_MC = 0,388; V = 0,043).",
    )

    chi_rows = []
    for _, r in chi_df.iterrows():
        chi_rows.append([
            r["Label"],
            "Eksternal" if "Eksternal" in r["Tipe_Validasi"] else "Input PCA",
            f"{_fmt_num_id(r['Chi2'], 2)} (df={int(r['df'])})",
            _fmt_p_id(r["p_Efektif"]),
            _fmt_num_id(r["Cramers_V"], 3),
            r["Catatan_Asumsi"],
            "Signifikan" if r["Signifikan"] else "Tidak Signifikan",
        ])
    _add_booktabs_table(
        doc,
        "Tabel 3.",
        "Hasil Uji Asosiasi Chi-Square dan Cramér's V pada Empat Variabel Kategorik (N = 2.213)",
        ["Variabel Kategorik", "Peran", "Chi-Square (df)", "p-value Efektif", "Cramér's V", "Catatan Asumsi", "Kesimpulan"],
        chi_rows,
        [2.7, 1.5, 2.2, 1.8, 1.5, 3.8, 1.9],
    )

    _add_prose(
        doc,
        "Analisis korelasi peringkat Spearman pada Tabel 4 dan Gambar 3 mengungkap dua paradoks perilaku yang berlawanan dengan asumsi pemasaran konvensional. "
        "Pertama, meskipun frekuensi transaksi (rho = 0,910; p < 0,001) dan pendapatan tahunan (rho = 0,853; p < 0,001) berasosiasi positif sangat kuat dengan total pengeluaran, frekuensi kunjungan situs web per bulan justru berasosiasi negatif signifikan terhadap total belanja (rho = -0,476; p < 0,001). "
        "Pola negatif tersebut dipicu oleh perilaku window-shopping pada segmen C0 yang sering membuka situs web tetapi jarang menyelesaikan transaksi bernilai besar. "
        "Kedua, jumlah transaksi menggunakan kupon diskon (NumDealsPurchases) tidak berasosiasi signifikan dengan peningkatan total pengeluaran pelanggan (rho = -0,015; p = 0,477), serta proporsi transaksi diskon pada segmen VIP hanya 8,3% berbanding jauh di bawah C3 sebesar 26,9%.",
    )

    sp_rows = []
    for _, r in sp_df.iterrows():
        sp_rows.append([
            r["Pasangan"],
            _fmt_num_id(r["Spearman_rho"], 3),
            _fmt_p_id(r["p_value"]),
            "Signifikan" if r["Signifikan"] else "Tidak Signifikan",
        ])
    _add_booktabs_table(
        doc,
        "Tabel 4.",
        "Ringkasan Korelasi Peringkat Spearman terhadap Total Pengeluaran Pelanggan (N = 2.213)",
        ["Pasangan Variabel", "Koefisien Spearman (ρ)", "p-value", "Status"],
        sp_rows,
        [6.8, 3.1, 2.4, 3.1],
    )
    _add_figure(
        doc,
        "fig5_spearman_paradox.png",
        "Gambar 3.",
        "Hubungan negatif frekuensi kunjungan web terhadap total pengeluaran serta ketiadaan korelasi pada transaksi diskon.",
    )

    _add_subheading(doc, "3.4 Keterbatasan Metodologis")
    _add_prose(
        doc,
        "Seluruh temuan uji Kruskal-Wallis, Mann-Whitney U, Chi-Square, dan korelasi Spearman dalam penelitian ini mengindikasikan asosiasi statistik serta tingkat separabilitas antarsegmen, bukan hubungan sebab-akibat. "
        "Penetapan efektivitas kausal dari rekomendasi promosi—seperti pemberian insentif retensi atau pengurangan iklan berbayar—tetap memerlukan pengujian lapangan terkontrol seperti A/B testing sebelum diterapkan menyeluruh. "
        "Selain itu, pengujian inferensia terhadap variabel yang ikut membentuk ruang PCA mengandung risiko sirkularitas (post-selection inference), sehingga validitas segmentasi paling objektif bertumpu pada ketiga variabel eksternal di luar input PCA.",
    )

    # =========================================================================
    # BAB IV — EVALUASI DAN HASIL PENGEMBANGAN DASHBOARD
    # =========================================================================
    _add_chapter_title(doc, "BAB IV", "EVALUASI DAN HASIL PENGEMBANGAN DASHBOARD", page_break_before=True)

    _add_subheading(doc, "4.1 Evaluasi Dashboard Penugasan 2 Berdasarkan Empat Prinsip Desain")
    _add_prose(
        doc,
        "Audit kritis terhadap dashboard Penugasan 2 (v2) dilakukan menggunakan empat prinsip desain antarmuka data analitik, yaitu affordances, accessibility, aesthetics, dan acceptance. "
        "Pada versi terdahulu, seluruh klaster ditampilkan dengan warna setara sehingga perhatian audiens tidak diarahkan ke penggerak pendapatan utama, judul grafik masih menyebut tipe visualisasi, sejumlah tabel masih memunculkan nama kolom mentah Python seperti MntWines dan Kidhome, serta histogram usia memakai frekuensi absolut sehingga kurva C2 (240 pelanggan) tampak tenggelam terhadap populasi besar C0 (1.016 pelanggan).",
    )
    _add_prose(
        doc,
        "Pada aspek keandalan dan akurasi (acceptance), ditemukan kesalahan substansial berupa klaim teks statis bahwa segmen C1 dan C2 menghasilkan lebih dari 80% pendapatan, padahal perhitungan aktual membuktikan porsinya sebesar 68,27%. "
        "Di samping itu, tiga data pencilan ekstrem masih lolos ke dalam dashboard v2 sehingga grafik distribusi pendapatan (boxplot) tertekan ke bawah akibat anomali $666.666. "
        "Rangkuman perbaikan dari versi Penugasan 2 (Before) menuju versi akhir UAS (After) disusun pada Tabel 5.",
    )

    eval_rows = [
        [
            "Affordances",
            "Warna merata tanpa penekanan; judul menyebut nama tipe grafik; garis kisi dan sumbu angka redundan; boxplot pendapatan tidak menyorot klaster terpilih.",
            "Penerapan strategic color highlighting (aksen fokus C1 & C2 vs slate redup); kontrol sorot fokus segmen; seluruh judul diubah menjadi judul aksi; garis kisi redundan dibersihkan.",
        ],
        [
            "Accessibility",
            "Kontras teks abu-abu #888 di bawah rasio WCAG AA (~4,2:1); nama fitur teknis mentah; histogram usia memakai frekuensi absolut; campuran istilah Inggris-Indonesia.",
            "Tombol alih tema Mode Gelap dan Mode Terang berstandar kontras >= WCAG AA serta palet ramah buta warna; terjemahan label Bahasa Indonesia; histogram usia berbasis persentase dengan garis median.",
        ],
        [
            "Aesthetics",
            "Margin antar-grafik tidak seragam; kartu strategi memiliki tinggi tetap 260 px yang memotong teks; spanduk teks panjang dan isi antar-tab masih tumpang-tindih.",
            "Penyeragaman tinggi serta margin per baris; heatmap 18 fitur dikelompokkan tematik; kartu tata letak responsif; penyederhanaan menjadi empat tab proporsional tanpa awalan angka.",
        ],
        [
            "Acceptance",
            "Narasi statis keliru mengklaim >80% pendapatan (aktual 68,27%); meloloskan 3 data pencilan ekstrem; KPI awal hanya deskriptif tanpa indikator risiko; input simulasi manual 21 kolom.",
            "Perhitungan angka dinamis dari N = 2.213; penyelarasan filter outlier notebook; pembaruan 4 KPI Hibrida; pemisahan tabel inferensia ke laporan; penyediaan 4 profil contoh cepat pada pemetaan segmen.",
        ],
    ]
    _add_booktabs_table(
        doc,
        "Tabel 5.",
        "Perbandingan Evaluasi Dashboard Penugasan 2 (Before) dan Penyempurnaan UAS (After)",
        ["Prinsip Desain", "Kondisi Dashboard Penugasan 2 (Before)", "Perbaikan pada Dashboard UAS v3 (After)"],
        eval_rows,
        [2.4, 6.4, 6.6],
    )

    _add_subheading(doc, "4.2 Arsitektur Dashboard Versi Akhir dan Hasil Visualisasi")
    _add_prose(
        doc,
        "Aplikasi dashboard UAS versi akhir (v3) disusun menjadi empat halaman tab utama berorientasi keputusan bisnis tanpa awalan angka—yakni Ringkasan Eksekutif, Profil Segmen, Rekomendasi Strategis, dan Pemetaan Segmen. "
        "Pengujian statistik inferensia yang bersifat akademis sengaja ditempatkan secara terpisah pada Bab III laporan dan materi presentasi agar antarmuka dashboard tetap bersih bagi pengguna bisnis dan terhindar dari pengulangan konten antartab.",
    )
    _add_body_para(
        doc,
        [
            (
                "Halaman Ringkasan Eksekutif menampilkan empat KPI Hibrida yang dirancang memadukan ukuran skala dan indikator aksi: Total Pendapatan ($1,34 juta dengan kontribusi 68,3% dari C1 dan C2), Pelanggan Valid (2.213 dengan 32,4% segmen bernilai tinggi), indikator peringatan dini (",
                False,
                False,
            ),
            ("leading indicator", False, True),
            (") VIP Pasif dengan jeda lebih dari 45 hari (55,6% atau 399 pelanggan yang membutuhkan retensi), serta metrik pengimbang (", False, False),
            ("counter-metric", False, True),
            (
                ") Rasio Diskon VIP (8,3% berbanding jauh lebih rendah dari 26,9% pada C3). "
                "Seluruh grafik pada halaman pertama tersebut—yakni batang populasi, batang kontribusi pendapatan, dan sebaran nilai terhadap frekuensi transaksi (Gambar 4)—terhubung secara interaktif dengan kontrol sorot segmen.",
                False,
                False,
            ),
        ],
    )
    _add_prose(
        doc,
        "Halaman Profil Segmen mengintegrasikan perbandingan makro lintas klaster (heatmap 18 fitur berlabel Bahasa Indonesia dan komposisi persentase enam kategori produk yang didominasi Wine serta Daging sebesar 69,5% hingga 85,0%) dengan analisis terperinci tiap klaster termasuk distribusi pendapatan bersih bebas pencilan $666.666 (Gambar 5). "
        "Halaman Rekomendasi Strategis merangkum matriks prioritas alokasi anggaran dan panduan operasional per segmen, sedangkan halaman Pemetaan Segmen memampukan tim pemasaran memetakan profil pelanggan baru ke klaster terdekat menggunakan pipeline terlatih RobustScaler, PCA, dan K-Means berbasis jarak centroid terdekat.",
    )
    _add_figure(
        doc,
        "fig2_value_vs_engagement.png",
        "Gambar 4.",
        "Pemetaan rata-rata pengeluaran terhadap frekuensi transaksi tiap segmen beserta garis acuan rata-rata populasi.",
    )
    _add_figure(
        doc,
        "fig4_income_spent_boxplot.png",
        "Gambar 5.",
        "Perbandingan sebaran pendapatan tahunan dan total pengeluaran per klaster setelah pembersihan pencilan ekstrem $666.666.",
    )
    _add_screenshot_frame(
        doc,
        "[SLOT LAMPIRAN TANGKAPAN LAYAR DASHBOARD STREAMLIT V3]",
        "Tempelkan tangkapan layar langsung aplikasi Streamlit v3 (Mode Gelap dan Mode Terang) untuk halaman Ringkasan Eksekutif, Profil Segmen, Rekomendasi Strategis, dan Pemetaan Segmen sebelum ekspor final ke PDF.",
    )

    _add_subheading(doc, "4.3 Ringkasan Tautan Luaran dan Perangkat Pengembang")
    _add_prose(
        doc,
        "Seluruh tautan evolusi dashboard (mulai dari versi awal hingga versi perbaikan UAS), perangkat lunak yang digunakan, tautan video presentasi hibrida, serta dek presentasi Canva tercantum pada Tabel 6.",
    )
    deliv_rows = [
        ["Dashboard Awal (v1 — branch main)", "https://absd-customer-seg.streamlit.app/"],
        ["Dashboard Penugasan 2 (v2 — branch feat/storytelling-with-data-refactor)", "https://customer-seg-after.streamlit.app/"],
        ["Dashboard UAS Final (v3 — branch feat/uas-final-refactor)", "[ISI TAUTAN STREAMLIT COMMUNITY CLOUD VERSI UAS FINAL]"],
        [
            "Perangkat Pengembang (Tools Dashboard)",
            "Python 3.13, Streamlit (antarmuka web 1.44+), Plotly 6.1.1 (grafik interaktif dua tema), Scikit-Learn 1.7.2 (RobustScaler, PCA, K-Means), SciPy 1.16.3 (uji inferensia), Pandas, NumPy, Joblib, Matplotlib (figur 300-DPI), dan Streamlit Community Cloud.",
        ],
        [
            "Video Presentasi (<= 10 Menit)",
            "[ISI TAUTAN YOUTUBE / GOOGLE DRIVE — FORMAT HIBRIDA SLIDE CANVA 12 HALAMAN + LIVE DEMO 4 TAB (~8 MENIT 30 DETIK)]",
        ],
        [
            "Dek Presentasi (PPT / Poster)",
            "Tautan Canva (12 Slide Executive Light, 16:9): https://canva.link/p1fwe3p4z3vxfmk | File ekspor lokal: Presentasi_UAS_Canva_12Slide.pptx.",
        ],
    ]
    _add_booktabs_table(
        doc,
        "Tabel 6.",
        "Daftar Tautan Luaran Tugas, Materi Presentasi, dan Spesifikasi Perangkat Pengembang",
        ["Komponen Luaran", "Tautan / Keterangan Teknis"],
        deliv_rows,
        [5.6, 9.8],
    )

    # =========================================================================
    # BAB V — REKOMENDASI STRATEGIS DAN PENUTUP (AKHIR CERITA)
    # =========================================================================
    _add_chapter_title(doc, "BAB V", "REKOMENDASI STRATEGIS DAN PENUTUP", page_break_before=True)

    _add_subheading(doc, "5.1 Rekomendasi Strategi Bisnis Berbasis Bukti")
    _add_prose(
        doc,
        "Berdasarkan profil perilaku dan temuan uji statistik pada Bab III, strategi alokasi anggaran pemasaran dirumuskan secara berbeda untuk tiap segmen sebagaimana diringkas pada Tabel 7. "
        "Pada Cluster 1 dan Cluster 2 yang berkontribusi 68,3% terhadap total pendapatan, perusahaan disarankan mengutamakan perlindungan margin dan retensi personal melalui katalog eksklusif, paket produk Wine serta Daging premium, serta layanan toko fisik tanpa mengandalkan diskon umum. "
        "Mengingat temuan Recency yang seragam (p = 0,956), perlu diterapkan pemicu kampanye interaksi ulang otomatis begitu jeda transaksi pelanggan VIP melampaui ambang 45 hari.",
    )
    _add_prose(
        doc,
        "Pada Cluster 3 (Smart Veterans, 24,1% pendapatan) yang menunjukkan intensitas transaksi kupon tertinggi (rata-rata 4,34 kali), promo terkurasi diarahkan untuk menjaga perputaran persediaan produk kebutuhan rumah tangga dan keluarga dengan anak remaja. "
        "Sebaliknya, untuk Cluster 0 (45,9% populasi tetapi hanya 7,6% pendapatan) dengan korelasi kunjungan situs web terhadap total belanja yang bernilai negatif (rho = -0,476), belanja iklan digital berbayar mahal perlu dipangkas dan digantikan dengan otomasi surel berbiaya rendah guna mendorong konversi pembelian awal produk esensial.",
    )

    prio_rows = [
        [
            "C2: Absolute Sultans",
            "Sangat Tinggi (27,2% Rev)",
            "Katalog Eksklusif & Concierge VIP",
            "Akses produk perdana, paket Wine & Daging, pencegahan jeda > 45 hari",
            "Retensi VIP dan margin per transaksi",
        ],
        [
            "C1: Traditional Affluents",
            "Sangat Tinggi (41,0% Rev)",
            "Toko Fisik & Katalog",
            "Layanan personal toko fisik, acara komunitas, pengingat belanja berkala",
            "Frekuensi kunjungan toko dan repeat purchase",
        ],
        [
            "C3: Smart Veterans",
            "Menengah (24,1% Rev)",
            "Situs Web & Notifikasi Promo",
            "Kupon terkurasi produk cepat laku, paket keluarga, poin loyalitas",
            "Rasio konversi promo dan perputaran stok",
        ],
        [
            "C0: Budget-Conscious Browsers",
            "Efisiensi Biaya (7,6% Rev)",
            "Surel Otomatis Berbiaya Rendah",
            "Pengurangan iklan berbayar, penawaran produk esensial bernilai ekonomis",
            "Penurunan biaya akuisisi (CAC) dan konversi awal",
        ],
    ]
    _add_booktabs_table(
        doc,
        "Tabel 7.",
        "Matriks Prioritas Alokasi Fokus, Kanal Utama, Aksi Kunci, dan Indikator Keberhasilan",
        ["Segmen", "Prioritas (Porsi Rev.)", "Kanal Utama", "Aksi Kunci", "Target Indikator (KPI)"],
        prio_rows,
        [2.8, 2.3, 2.6, 4.7, 3.0],
    )

    _add_subheading(doc, "5.2 Kesimpulan")
    _add_prose(
        doc,
        "Penyempurnaan dashboard segmentasi pelanggan versi UAS berhasil memperbaiki akurasi fakta bisnis (koreksi porsi pendapatan C1 dan C2 dari klaim >80% menjadi 68,27%), menjaga keutuhan distribusi melalui penyelarasan penyaringan pencilan pada N = 2.213 pelanggan, serta memenuhi keempat prinsip visualisasi data melalui dukungan dua tema berstandar kontras WCAG AA dan empat halaman kerja non-tumpang-tindih. "
        "Uji inferensia non-parametrik memvalidasi separabilitas daya beli antarklaster secara tajam sekaligus mengungkap keseragaman jeda belanja terakhir sebagai risiko retensi utama yang perlu ditangani secara proaktif.",
    )

    # =========================================================================
    # LAMPIRAN — REFLEKSI PELAKSANAAN PROYEK KELOMPOK (SOAL 3a–3e)
    # =========================================================================
    _add_chapter_title(doc, "LAMPIRAN", "REFLEKSI PELAKSANAAN PROYEK KELOMPOK", page_break_before=True)
    _add_prose(
        doc,
        "Bagian lampiran ini disiapkan untuk menjawab pertanyaan evaluasi pelaksanaan proyek kelompok (Soal 3 butir a sampai e). "
        "Silakan mengganti seluruh bagian bertanda kurung siku di bawah ini sesuai catatan aktual kelompok Anda dan menyertakan berkas draf jurnal sebagai lampiran.",
    )

    _add_subheading(doc, "A. Nomor Kelompok dan Tema Proyek (Soal 3a)")
    _add_prose(doc, "[Lengkapi: Nomor kelompok Anda serta judul atau tema proyek kelompok yang dikerjakan pada mata kuliah Presentasi Data dan Storytelling.]")

    _add_subheading(doc, "B. Peran Mahasiswa dalam Pengerjaan Tugas Kelompok (Soal 3b)")
    _add_prose(doc, "[Lengkapi: Uraikan secara spesifik pembagian tugas dan kontribusi teknis maupun koordinasi Anda di dalam kelompok, seperti pengolahan data, pemodelan, perancangan visualisasi, penyusunan narasi, atau penulisan draf jurnal.]")

    _add_subheading(doc, "C. Kendala Pelaksanaan dan Upaya Penyelesaian (Soal 3c)")
    _add_prose(doc, "[Lengkapi: Jelaskan kendala teknis (misalnya pembersihan data, sinkronisasi fitur, atau deployment) maupun kendala non-teknis selama bekerja dalam kelompok beserta langkah mitigasi yang dilakukan.]")

    _add_subheading(doc, "D. Status Penyusunan Draf Jurnal, Jurnal Tujuan, dan Lampiran (Soal 3d)")
    _add_prose(doc, "[Lengkapi: Nyatakan status terkini penyusunan draf jurnal, tuliskan nama jurnal atau prosiding ilmiah yang dituju, serta lampirkan berkas draf jurnal tersebut bersama pengumpulan laporan UAS.]")

    _add_subheading(doc, "E. Evaluasi Kelompok Lain Terbaik dan Alasan Pemilihan (Soal 3e)")
    _add_prose(doc, "[Lengkapi: Sebutkan satu kelompok lain yang penjelasannya paling lengkap dan menarik, beserta alasan analitis berdasarkan kejelasan alur cerita data, kualitas visualisasi, ketajaman analisis, serta pembawaan presentasi.]")

    try:
        doc.save(DOCX_PATH)
        return DOCX_PATH
    except PermissionError:
        doc.save(FALLBACK_DOCX_PATH)
        return FALLBACK_DOCX_PATH


if __name__ == "__main__":
    out = build_docx()
    print("DOCX generated:", out)
