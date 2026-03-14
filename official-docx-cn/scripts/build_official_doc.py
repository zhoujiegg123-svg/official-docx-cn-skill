#!/usr/bin/env python3
import argparse
import re
import shutil
from pathlib import Path

from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_LINE_SPACING
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt


def parse_args():
    parser = argparse.ArgumentParser(description="Build a Chinese official-style DOCX from Markdown or DOCX.")
    parser.add_argument("--src", required=True, help="Source Markdown or DOCX path")
    parser.add_argument("--out", required=True, help="Output DOCX path")
    parser.add_argument("--desktop-copy", help="Optional additional DOCX output path")
    return parser.parse_args()


def set_run_fonts(run, east_asia, size=16):
    run.font.name = "Times New Roman"
    run.font.size = Pt(size)
    rpr = run._element.get_or_add_rPr()
    rfonts = rpr.rFonts
    if rfonts is None:
        rfonts = OxmlElement("w:rFonts")
        rpr.insert(0, rfonts)
    rfonts.set(qn("w:ascii"), "Times New Roman")
    rfonts.set(qn("w:hAnsi"), "Times New Roman")
    rfonts.set(qn("w:cs"), "Times New Roman")
    rfonts.set(qn("w:eastAsia"), east_asia)


def set_keep_with_next(paragraph):
    ppr = paragraph._element.get_or_add_pPr()
    keep = OxmlElement("w:keepNext")
    ppr.append(keep)


def base_paragraph(paragraph):
    paragraph.paragraph_format.space_before = Pt(0)
    paragraph.paragraph_format.space_after = Pt(0)
    paragraph.paragraph_format.line_spacing_rule = WD_LINE_SPACING.EXACTLY
    paragraph.paragraph_format.line_spacing = Pt(28)
    return paragraph


def add_page_number(paragraph):
    left = paragraph.add_run("— ")
    set_run_fonts(left, "宋体", 14)

    run = paragraph.add_run()
    fld_begin = OxmlElement("w:fldChar")
    fld_begin.set(qn("w:fldCharType"), "begin")
    instr = OxmlElement("w:instrText")
    instr.set(qn("xml:space"), "preserve")
    instr.text = "PAGE"
    fld_end = OxmlElement("w:fldChar")
    fld_end.set(qn("w:fldCharType"), "end")
    run._r.append(fld_begin)
    run._r.append(instr)
    run._r.append(fld_end)
    set_run_fonts(run, "宋体", 14)

    right = paragraph.add_run(" —")
    set_run_fonts(right, "宋体", 14)


def add_title(doc, text):
    p = base_paragraph(doc.add_paragraph())
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    set_keep_with_next(p)
    run = p.add_run(text)
    set_run_fonts(run, "方正小标宋_GBK", 22)


def add_blank(doc, keep=False):
    p = base_paragraph(doc.add_paragraph())
    if keep:
        set_keep_with_next(p)
    p.add_run("")


def add_author(doc, text):
    p = base_paragraph(doc.add_paragraph())
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    set_keep_with_next(p)
    run = p.add_run(text)
    set_run_fonts(run, "方正楷体_GBK", 16)


def add_level_2(doc, text):
    p = base_paragraph(doc.add_paragraph())
    p.paragraph_format.first_line_indent = Pt(32)
    set_keep_with_next(p)
    run = p.add_run(text)
    set_run_fonts(run, "方正黑体_GBK", 16)


def add_level_3(doc, text):
    p = base_paragraph(doc.add_paragraph())
    p.paragraph_format.first_line_indent = Pt(32)
    set_keep_with_next(p)
    run = p.add_run(text)
    set_run_fonts(run, "方正楷体_GBK", 16)


def add_level_3_with_body(doc, heading, body):
    p = base_paragraph(doc.add_paragraph())
    p.paragraph_format.first_line_indent = Pt(32)
    head = p.add_run(heading)
    set_run_fonts(head, "方正楷体_GBK", 16)
    if body:
        tail = p.add_run(body)
        set_run_fonts(tail, "方正仿宋_GBK", 16)


def add_body(doc, text):
    p = base_paragraph(doc.add_paragraph())
    p.paragraph_format.first_line_indent = Pt(32)
    run = p.add_run(text)
    set_run_fonts(run, "方正仿宋_GBK", 16)


def normalize_text(text):
    text = text.replace("\u3000", " ").strip()
    return re.sub(r'"([^"]+)"', r"“\1”", text)


def is_date_line(text):
    compact = text.replace(" ", "")
    if re.fullmatch(r"[（(]?\d{4}年\d{1,2}月\d{1,2}日[）)]?", compact):
        return True
    return False


def is_author_line(text):
    compact = text.replace(" ", "")
    return 1 < len(compact) <= 8 and not re.match(r"^[一二三四五六七八九十]+、", compact)


def is_signature_line(text):
    return is_date_line(text) or is_author_line(text)


def is_level_2_heading(text):
    return bool(re.match(r"^[一二三四五六七八九十]+、", text))


def split_level_3(text):
    if not re.match(r"^[一二三四五六七八九十]+是", text):
        return None
    match = re.match(r"^([一二三四五六七八九十]+是[^。！？；：]*[。])(.*)$", text)
    if match:
        return match.group(1), match.group(2)
    return text, ""


def classify_lines(lines):
    title = ""
    author = ""
    body = []
    for idx, raw in enumerate(lines):
        line = normalize_text(raw)
        if not line:
            continue
        if not title:
            title = line
            continue
        if not author and idx <= 2 and is_signature_line(line):
            author = line
            continue
        if is_level_2_heading(line):
            body.append(("h2", line))
            continue
        split = split_level_3(line)
        if split:
            heading, tail = split
            if tail:
                body.append(("h3p", heading, tail))
            else:
                body.append(("h3", heading))
            continue
        body.append(("p", line))
    return title, author, body


def parse_markdown(path):
    title = ""
    author = ""
    body = []
    for raw in path.read_text(encoding="utf-8").splitlines():
        line = raw.strip()
        if not line:
            continue
        if line.startswith("# "):
            title = normalize_text(line[2:].strip())
            continue
        if line.startswith("## "):
            text = normalize_text(line[3:].strip())
            if not author and is_signature_line(text):
                author = text
            else:
                body.append(("h2", text))
            continue
        split = split_level_3(normalize_text(line))
        if split:
            heading, tail = split
            if tail:
                body.append(("h3p", heading, tail))
            else:
                body.append(("h3", heading))
            continue
        body.append(("p", normalize_text(line)))
    return title, author, body


def parse_docx(path):
    src_doc = Document(str(path))
    lines = []
    for paragraph in src_doc.paragraphs:
        text = "".join(run.text for run in paragraph.runs) if paragraph.runs else paragraph.text
        text = normalize_text(text)
        if text:
            lines.append(text)
    return classify_lines(lines)


def parse_source(path):
    suffix = path.suffix.lower()
    if suffix == ".md":
        return parse_markdown(path)
    if suffix == ".docx":
        return parse_docx(path)
    raise ValueError(f"Unsupported source type: {suffix}")


def build_doc(src, out, desktop_copy=None):
    title_text, author_text, body = parse_source(src)

    doc = Document()
    doc.settings.odd_and_even_pages_header_footer = True
    sec = doc.sections[0]
    sec.page_width = Cm(21)
    sec.page_height = Cm(29.7)
    sec.top_margin = Cm(3.7)
    sec.bottom_margin = Cm(3.5)
    sec.left_margin = Cm(2.8)
    sec.right_margin = Cm(2.6)

    odd_footer = base_paragraph(sec.footer.paragraphs[0])
    odd_footer.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    add_page_number(odd_footer)

    even_footer = base_paragraph(sec.even_page_footer.paragraphs[0])
    even_footer.alignment = WD_ALIGN_PARAGRAPH.LEFT
    add_page_number(even_footer)

    add_title(doc, title_text)
    if author_text:
        add_author(doc, author_text)
        add_blank(doc, keep=True)
    else:
        add_blank(doc, keep=True)

    for idx, item in enumerate(body):
        kind = item[0]
        if kind == "h2":
            add_level_2(doc, item[1])
        elif kind == "h3":
            add_level_3(doc, item[1])
        elif kind == "h3p":
            add_level_3_with_body(doc, item[1], item[2])
        else:
            add_body(doc, item[1])

        if idx == len(body) - 1:
            continue

    out.parent.mkdir(parents=True, exist_ok=True)
    doc.save(str(out))
    if desktop_copy:
        desktop_path = Path(desktop_copy)
        desktop_path.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(out, desktop_path)


def main():
    args = parse_args()
    src = Path(args.src).expanduser().resolve()
    out = Path(args.out).expanduser().resolve()
    if not src.exists():
        raise FileNotFoundError(f"Source file not found: {src}")
    build_doc(src, out, args.desktop_copy)


if __name__ == "__main__":
    main()

