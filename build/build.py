"""Build decks (.pptx), handouts (.docx), teacher guide (.docx) and glossary from content/*.md.

Run from the repo root:  python3 build/build.py
"""
import math
import re
import sys
from pathlib import Path

from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.shared import Pt as DPt, RGBColor as DRGB
from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.util import Inches, Pt

sys.path.insert(0, str(Path(__file__).parent))
from parse import load_all  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
DIST = ROOT / "dist"
DIAG = ROOT / "diagrams" / "out"
FONT = "Calibri"
CREDIT = "Adapted, with permission, from the microeconomics course by Prof. Vishy Pingali, IIM Ahmedabad"

NAVY = RGBColor(0x1F, 0x2A, 0x44)
CREAM = RGBColor(0xFF, 0xF8, 0xF0)
WHITE = RGBColor(0xFF, 0xFF, 0xFF)
GREY = RGBColor(0x6B, 0x72, 0x80)
TYPE_STYLE = {  # label, colour
    "title": ("", RGBColor(0xF2, 0x6B, 0x3A)),
    "puzzle": ("PUZZLE", RGBColor(0x8E, 0x44, 0xAD)),
    "concept": ("BIG IDEA", RGBColor(0x1A, 0x9E, 0x8F)),
    "activity": ("ACTIVITY", RGBColor(0xF2, 0x6B, 0x3A)),
    "check": ("QUICK CHECK", RGBColor(0x3C, 0x5B, 0xD6)),
    "levelup": ("LEVEL UP (optional)", RGBColor(0x1F, 0x2A, 0x44)),
    "recap": ("RECAP", RGBColor(0x2E, 0x9E, 0x4F)),
}

W, H = 13.333, 7.5
WARNINGS = []


def fit_size(texts, width_in, height_in, start, minimum=16, line_gap=1.25, para_gap=0.35):
    """Largest font size (pt) at which the paragraphs fit the box; estimate only."""
    size = start
    while size >= minimum:
        chars_per_line = max(1, (width_in * 72) / (size * 0.47))
        lines = sum(max(1, math.ceil(len(t) / chars_per_line)) for t in texts)
        need = (lines * size * line_gap + len(texts) * size * para_gap) / 72
        if need <= height_in:
            return size, True
        size -= 1
    return minimum, False


def add_text(slide, x, y, w, h, paras, size, bold=False, color=NAVY, bullets=False, align=None, anchor=MSO_ANCHOR.TOP, gap=0.35):
    box = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = box.text_frame
    tf.word_wrap = True
    tf.vertical_anchor = anchor
    tf.margin_left = tf.margin_right = Inches(0.05)
    for i, t in enumerate(paras):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.space_after = Pt(size * gap)
        if align:
            p.alignment = align
        if bullets and not re.match(r"\d+\. ", t):
            r0 = p.add_run()
            r0.text = "●  "
            r0.font.size = Pt(size * 0.7)
            r0.font.color.rgb = TYPE_STYLE["concept"][1]
            r0.font.name = FONT
        r = p.add_run()
        r.text = t
        r.font.size = Pt(size)
        r.font.bold = bold
        r.font.color.rgb = color
        r.font.name = FONT
    return box


def rect(slide, x, y, w, h, fill, shape=MSO_SHAPE.RECTANGLE):
    s = slide.shapes.add_shape(shape, Inches(x), Inches(y), Inches(w), Inches(h))
    s.fill.solid()
    s.fill.fore_color.rgb = fill
    s.line.fill.background()
    s.shadow.inherit = False
    return s


def add_table(slide, rows, x, y, w, h, accent, wide=False):
    nr, nc = len(rows), len(rows[0])
    size = 22 if nr <= 6 else 18 if nr <= 10 else 14
    if nc >= 5:
        size = min(size, 16)
    if wide:
        size = 18 if h / nr >= 0.5 else 16
    row_h = min(h / nr, 0.6)
    gt = slide.shapes.add_table(nr, nc, Inches(x), Inches(y), Inches(w), Inches(row_h * nr))
    tbl = gt.table
    for r, row in enumerate(rows):
        for c in range(nc):
            cell = tbl.cell(r, c)
            cell.text = row[c] if c < len(row) else ""
            cell.margin_left = cell.margin_right = Inches(0.06)
            cell.margin_top = cell.margin_bottom = Inches(0.03)
            cell.vertical_anchor = MSO_ANCHOR.MIDDLE
            cell.fill.solid()
            cell.fill.fore_color.rgb = accent if r == 0 else (WHITE if r % 2 else RGBColor(0xF3, 0xF4, 0xF6))
            for p in cell.text_frame.paragraphs:
                p.alignment = PP_ALIGN.CENTER
                for run in p.runs:
                    run.font.size = Pt(size)
                    run.font.name = FONT
                    run.font.bold = r == 0
                    run.font.color.rgb = WHITE if r == 0 else NAVY


def notes_text(s):
    n = s["notes"]
    order = [("Takeaway", "TAKEAWAY"), ("Say", "SAY"), ("Wrong", "WATCH FOR"), ("More", "MORE EXAMPLES"),
             ("Paper", "PAPER VERSION"), ("Answer", "ANSWERS")]
    out = [f"TIME: {s['minutes']:g} min"]
    out += [f"{label}: {n[k]}" for k, label in order if n.get(k)]
    return "\n\n".join(out)


def build_slide(prs, sess, s, idx, total):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    bg = slide.background.fill
    bg.solid()
    bg.fore_color.rgb = CREAM
    label, accent = TYPE_STYLE.get(s["type"], TYPE_STYLE["concept"])
    where = f"{sess['code']} {s.get('title', '')[:40]}"

    if s["type"] == "title":
        rect(slide, 0, 0, W, H, NAVY)
        rect(slide, 0.8, 2.15, 1.2, 0.12, accent)
        add_text(slide, 0.8, 0.9, 11.5, 1.2, [sess["code"].replace("S", "Session ")], 24, color=RGBColor(0xFF, 0xC8, 0xA8))
        tsize, ok = fit_size([s["title"]], 11.5, 1.8, 54, 32)
        add_text(slide, 0.8, 2.45, 11.5, 2.0, [s["title"]], tsize, bold=True, color=WHITE)
        if s["bullets"]:
            add_text(slide, 0.8, 4.6, 11.5, 1.8, s["bullets"], 24, color=RGBColor(0xE5, 0xE7, 0xEB))
        add_text(slide, 0.8, 6.75, 11.8, 0.4, [CREDIT], 12, color=RGBColor(0xB8, 0xBE, 0xC9))
    else:
        rect(slide, 0, 0, 0.22, H, accent)
        if label:
            tag = rect(slide, 0.6, 0.35, 0.25 + 0.13 * len(label), 0.42, accent, MSO_SHAPE.ROUNDED_RECTANGLE)
            tf = tag.text_frame
            tf.margin_top = tf.margin_bottom = Inches(0)
            p = tf.paragraphs[0]
            p.alignment = PP_ALIGN.CENTER
            r = p.add_run()
            r.text = label
            r.font.size = Pt(14)
            r.font.bold = True
            r.font.color.rgb = WHITE
            r.font.name = FONT
        tsize, ok = fit_size([s["title"]], 12.0, 1.15, 36, 26)
        if not ok:
            WARNINGS.append(f"{where}: title may overflow")
        add_text(slide, 0.6, 0.85, 12.1, 1.2, [s["title"]], tsize, bold=True, anchor=MSO_ANCHOR.MIDDLE)

        kw = s.get("keyword")
        body_top, body_bottom = 2.2, (5.55 if kw else 6.75)
        table = s.get("table")
        # Wide mode: tables with wordy cells go full width under the bullets.
        wide = bool(table) and max(len(c) for row in table[1:] for c in row) >= 20
        has_side = bool(s.get("visual") or table) and not wide
        text_w = 6.0 if has_side else 12.0
        if s["bullets"]:
            gap = 0.5 if (has_side or wide) else 0.8
            avail = 0.62 * len(s["bullets"]) if wide else body_bottom - body_top
            bsize, ok = fit_size(s["bullets"], text_w - 0.5, avail, 22 if wide else (28 if has_side else 30), 16,
                                 para_gap=0.4)
            if not ok:
                WARNINGS.append(f"{where}: bullets may overflow")
            add_text(slide, 0.6, body_top, text_w, avail, s["bullets"], bsize, bullets=True, gap=gap)
        side_x = 6.9 if s["bullets"] else 0.9
        side_w = 6.0 if s["bullets"] else 11.5
        if wide:
            top = body_top + (0.62 * len(s["bullets"]) + 0.15 if s["bullets"] else 0)
            add_table(slide, table, 0.6, top, 12.1, body_bottom - top, accent, wide=True)
            if len(table) * 0.5 > body_bottom - top + 0.2:
                WARNINGS.append(f"{where}: wide table may overflow")
        elif table:
            add_table(slide, table, side_x, body_top, side_w, body_bottom - body_top, accent)
        elif s.get("visual"):
            img = DIAG / f"{s['visual']}.png"
            if not img.exists():
                WARNINGS.append(f"{where}: missing diagram {img.name}")
            else:
                avail_h = body_bottom - body_top
                pic = slide.shapes.add_picture(str(img), Inches(side_x), Inches(body_top), height=Inches(avail_h))
                if pic.width > Inches(side_w):
                    ratio = Inches(side_w) / pic.width
                    pic.width = Inches(side_w)
                    pic.height = int(pic.height * ratio)
                pic.left = int(Inches(side_x) + (Inches(side_w) - pic.width) / 2)
        if kw:
            box = rect(slide, 0.6, 5.75, 12.1, 1.0, RGBColor(0xFF, 0xEC, 0xD9), MSO_SHAPE.ROUNDED_RECTANGLE)
            tf = box.text_frame
            tf.word_wrap = True
            tf.margin_left = Inches(0.25)
            p = tf.paragraphs[0]
            p.alignment = PP_ALIGN.LEFT
            r1 = p.add_run()
            r1.text = f"KEY WORD:  {kw[0]}  "
            r1.font.bold = True
            r2 = p.add_run()
            r2.text = f"= {kw[1]}"
            ksize, ok = fit_size([r1.text + r2.text], 11.5, 0.8, 22, 15)
            for r in (r1, r2):
                r.font.size = Pt(ksize)
                r.font.color.rgb = NAVY
                r.font.name = FONT
        add_text(slide, 0.6, 7.0, 12.1, 0.35, [f"{sess['code']}  {sess['title']}      {idx}/{total}"], 12, color=GREY,
                 align=PP_ALIGN.RIGHT)
    slide.notes_slide.notes_text_frame.text = notes_text(s)


def new_prs(title="Money, Choices and Markets"):
    prs = Presentation()
    prs.slide_width, prs.slide_height = Inches(W), Inches(H)
    cp = prs.core_properties
    cp.title = title
    cp.author = "Money, Choices and Markets course"
    cp.subject = "Microeconomics for ages 13 to 15"
    cp.comments = CREDIT
    cp.keywords = "economics; microeconomics; teenagers"
    return prs


def safe_name(sess):
    """File name that works on Windows, Mac, phones and email: letters, digits, underscores only."""
    words = re.sub(r"[^A-Za-z0-9 ]+", " ", sess["title"].split(":")[0].replace("'", "")).split()
    return f"{sess['code']}_" + "_".join(words)


def save_show(prs_path, show_path):
    """Copy a .pptx to .ppsx (opens straight into slide show) by changing the main content type."""
    import zipfile
    main_pptx = "application/vnd.openxmlformats-officedocument.presentationml.presentation.main+xml"
    main_ppsx = "application/vnd.openxmlformats-officedocument.presentationml.slideshow.main+xml"
    with zipfile.ZipFile(prs_path) as zin, zipfile.ZipFile(show_path, "w", zipfile.ZIP_DEFLATED) as zout:
        for item in zin.infolist():
            data = zin.read(item.filename)
            if item.filename == "[Content_Types].xml":
                data = data.replace(main_pptx.encode(), main_ppsx.encode())
            zout.writestr(item, data)


def build_decks(sessions):
    decks, shows = DIST / "decks", DIST / "slideshows"
    for folder in (decks, shows):
        folder.mkdir(parents=True, exist_ok=True)
        for old in list(folder.glob("*.pptx")) + list(folder.glob("*.ppsx")):
            old.unlink()
    combined = new_prs("Money, Choices and Markets: all 12 sessions")
    for sess in sessions:
        prs = new_prs(f"{sess['code']}: {sess['title']}")
        n = len(sess["slides"])
        for i, s in enumerate(sess["slides"], 1):
            build_slide(prs, sess, s, i, n)
            build_slide(combined, sess, s, i, n)
        name = safe_name(sess)
        prs.save(decks / f"{name}.pptx")
        save_show(decks / f"{name}.pptx", shows / f"{name}.ppsx")
    combined.save(DIST / "Money_Choices_Markets_ALL_SESSIONS.pptx")
    save_show(DIST / "Money_Choices_Markets_ALL_SESSIONS.pptx", shows / "Money_Choices_Markets_ALL_SESSIONS.ppsx")


# ---------------- Word documents ----------------

def doc_base(title, subtitle=None):
    d = Document()
    st = d.styles["Normal"]
    st.font.name = FONT
    st.font.size = DPt(12)
    h = d.add_heading(title, 0)
    if subtitle:
        p = d.add_paragraph(subtitle)
        p.runs[0].italic = True
    return d


def build_handouts(sessions):
    out = DIST / "handouts"
    out.mkdir(parents=True, exist_ok=True)
    for sess in sessions:
        d = doc_base(f"{sess['code']}: {sess['title']}", "Student handout. " + CREDIT)
        d.add_heading("By the end of this session, I can...", 1)
        for x in sess["icans"]:
            d.add_paragraph(x, style="List Bullet")
        kws = [s["keyword"] for s in sess["slides"] if s.get("keyword")]
        if kws:
            d.add_heading("Key words", 1)
            t = d.add_table(rows=1, cols=3)
            t.style = "Light Grid Accent 1"
            for c, txt in enumerate(["Word", "What it means", "Hindi"]):
                t.rows[0].cells[c].text = txt
            for k in kws:
                row = t.add_row().cells
                for c in range(3):
                    row[c].text = k[c]
        d.add_heading("The ideas, explained", 1)
        for s in sess["slides"]:
            if s["type"] in ("title", "check", "recap"):
                continue
            d.add_heading(s["title"] + ("  (optional challenge)" if s["type"] == "levelup" else ""), 2)
            for b in s["bullets"]:
                d.add_paragraph(b, style="List Bullet")
            if s.get("table"):
                rows = s["table"]
                t = d.add_table(rows=len(rows), cols=len(rows[0]))
                t.style = "Light Grid Accent 1"
                for r, row in enumerate(rows):
                    for c, txt in enumerate(row):
                        t.cell(r, c).text = txt
            if s.get("visual") and (DIAG / f"{s['visual']}.png").exists():
                from docx.shared import Inches as DIn
                d.add_picture(str(DIAG / f"{s['visual']}.png"), width=DIn(4.2))
            n = s["notes"]
            if n.get("More"):
                p = d.add_paragraph()
                p.add_run("More examples: ").bold = True
                p.add_run(n["More"])
            if n.get("Takeaway") and s["type"] in ("concept", "levelup", "puzzle"):
                p = d.add_paragraph()
                r = p.add_run("Remember: " + n["Takeaway"])
                r.bold = True
                r.font.color.rgb = DRGB(0x1A, 0x9E, 0x8F)
        if sess["wrongs"]:
            d.add_heading("Careful! Common mistakes", 1)
            for x in sess["wrongs"]:
                d.add_paragraph(x, style="List Bullet")
        checks = [s for s in sess["slides"] if s["type"] == "check"]
        if checks:
            d.add_heading("Practice questions", 1)
            for s in checks:
                for b in s["bullets"]:
                    d.add_paragraph(b, style="List Number")
            d.add_heading("Spot it this week", 2)
            recaps = [s for s in sess["slides"] if s["type"] == "recap"]
            for s in recaps:
                if s["notes"].get("Paper"):
                    d.add_paragraph(s["notes"]["Paper"])
            d.add_page_break()
            d.add_heading("Answers (check after you try!)", 1)
            for s in checks:
                if s["notes"].get("Answer"):
                    d.add_paragraph(s["notes"]["Answer"])
        d.save(out / f"{sess['code']}_handout.docx")


def build_teacher_guide(sessions):
    d = doc_base("Money, Choices and Markets: Teacher Guide", CREDIT)
    d.add_paragraph(
        "This course has 12 sessions of about 50 minutes for students aged 13 to 15. Each session has a deck with "
        "speaker notes, a student handout, and this guide. Every activity has a paper version for classes without a "
        "projector. LEVEL UP slides are optional challenges: skip them if time is short.")
    d.add_heading("How to use the speaker notes", 1)
    for x in ["TAKEAWAY: one sentence you can say with confidence.", "SAY: a simple script.",
              "WATCH FOR: wrong ideas students often have.", "MORE EXAMPLES: use these if students look lost.",
              "PAPER VERSION: how to run it with chalk and paper.", "ANSWERS: for the quick checks."]:
        d.add_paragraph(x, style="List Bullet")
    for sess in sessions:
        d.add_page_break()
        d.add_heading(f"{sess['code']}: {sess['title']}", 1)
        total = sum(s["minutes"] for s in sess["slides"])
        d.add_paragraph(f"Total planned time: {total:g} minutes.  Materials: {sess['materials'] or 'board, chalk'}")
        d.add_heading("Learning goals (I can...)", 2)
        for x in sess["icans"]:
            d.add_paragraph(x, style="List Bullet")
        d.add_heading("Wrong ideas to expect", 2)
        for x in sess["wrongs"]:
            d.add_paragraph(x, style="List Bullet")
        d.add_heading("Minute-by-minute plan", 2)
        t = d.add_table(rows=1, cols=4)
        t.style = "Light Grid Accent 1"
        for c, txt in enumerate(["Min", "Slide", "Type", "Takeaway"]):
            t.rows[0].cells[c].text = txt
        clock = 0
        for i, s in enumerate(sess["slides"], 1):
            row = t.add_row().cells
            row[0].text = f"{clock:g}-{clock + s['minutes']:g}"
            row[1].text = f"{i}. {s['title']}"
            row[2].text = s["type"]
            row[3].text = s["notes"].get("Takeaway", "")
            clock += s["minutes"]
        acts = [s for s in sess["slides"] if s["notes"].get("Paper") and s["type"] != "recap"]
        if acts:
            d.add_heading("Activities (paper versions)", 2)
            for s in acts:
                p = d.add_paragraph()
                p.add_run(s["title"] + ": ").bold = True
                p.add_run(s["notes"]["Paper"])
        checks = [s for s in sess["slides"] if s["notes"].get("Answer")]
        if checks:
            d.add_heading("Answer key", 2)
            for s in checks:
                p = d.add_paragraph()
                p.add_run(s["title"] + ": ").bold = True
                p.add_run(s["notes"]["Answer"])
    d.save(DIST / "Teacher_Guide.docx")


def load_glossary_extra():
    """content/glossary.md: Hindi words for KeyWord terms, plus extra terms (rows with a Meaning)."""
    hindi, extra = {}, []
    for line in (ROOT / "content" / "glossary.md").read_text(encoding="utf-8").splitlines():
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) != 4 or cells[0] in ("Term", "") or set(cells[0]) <= set("-"):
            continue
        hindi[cells[0].lower()] = cells[2]
        if cells[1]:
            extra.append(((cells[0], cells[1], cells[2]), cells[3]))
    return hindi, extra


def add_hindi(sessions):
    hindi, _ = load_glossary_extra()
    for sess in sessions:
        for s in sess["slides"]:
            if s.get("keyword") and not s["keyword"][2]:
                s["keyword"][2] = hindi.get(s["keyword"][0].lower(), "")
                if not s["keyword"][2]:
                    WARNINGS.append(f"{sess['code']}: no Hindi word for {s['keyword'][0]}")


def build_glossary(sessions):
    _, extra = load_glossary_extra()
    seen = {}
    for sess in sessions:
        for s in sess["slides"]:
            if s.get("keyword") and s["keyword"][0].lower() not in seen:
                seen[s["keyword"][0].lower()] = (s["keyword"], sess["code"])
    for kw, code in extra:
        seen.setdefault(kw[0].lower(), (kw, code))
    items = sorted(seen.values(), key=lambda x: x[0][0].lower())
    d = doc_base("Glossary: Money, Choices and Markets", "Plain-English meanings, with Hindi words to help.")
    t = d.add_table(rows=1, cols=4)
    t.style = "Light Grid Accent 1"
    for c, txt in enumerate(["Word", "What it means", "Hindi", "Session"]):
        t.rows[0].cells[c].text = txt
    md = ["# Glossary", "", "| Word | What it means | Hindi | Session |", "|---|---|---|---|"]
    for (term, meaning, hindi), code in items:
        row = t.add_row().cells
        for c, txt in enumerate([term, meaning, hindi, code]):
            row[c].text = txt
        md.append(f"| {term} | {meaning} | {hindi} | {code} |")
    d.save(DIST / "Glossary.docx")
    (DIST / "Glossary.md").write_text("\n".join(md) + "\n", encoding="utf-8")
    return len(items)


def build_bridge():
    """Convert content/bridge.md (headings, bullets, tables, paragraphs) to dist/IGCSE_Bridge.docx."""
    src = (ROOT / "content" / "bridge.md").read_text(encoding="utf-8").splitlines()
    d = Document()
    d.styles["Normal"].font.name = FONT
    d.styles["Normal"].font.size = DPt(11)
    rows = []

    def flush_table():
        cells = [[c.strip() for c in r.strip().strip("|").split("|")] for r in rows
                 if not set(r.replace("|", "").strip()) <= set("-: ")]
        t = d.add_table(rows=len(cells), cols=len(cells[0]))
        t.style = "Light Grid Accent 1"
        for i, r in enumerate(cells):
            for j, c in enumerate(r):
                t.cell(i, j).text = c
        rows.clear()

    for line in src:
        if line.startswith("|"):
            rows.append(line)
            continue
        if rows:
            flush_table()
        if line.startswith("# "):
            d.add_heading(line[2:], 0)
        elif line.startswith("### "):
            d.add_heading(line[4:], 2)
        elif line.startswith("## "):
            d.add_heading(line[3:], 1)
        elif line.startswith("- "):
            d.add_paragraph(line[2:], style="List Bullet")
        elif line.strip():
            d.add_paragraph(line)
    if rows:
        flush_table()
    d.save(DIST / "IGCSE_Bridge.docx")
    (DIST / "IGCSE_Bridge.md").write_text("\n".join(src) + "\n", encoding="utf-8")


def main():
    sessions = load_all(ROOT / "content")
    add_hindi(sessions)
    (DIST / "decks").mkdir(parents=True, exist_ok=True)
    build_decks(sessions)
    build_handouts(sessions)
    build_teacher_guide(sessions)
    n = build_glossary(sessions)
    build_bridge()
    slides = sum(len(s["slides"]) for s in sessions)
    print(f"Built {len(sessions)} sessions, {slides} slides, {n} glossary terms.")
    for w in WARNINGS:
        print("WARN", w)


if __name__ == "__main__":
    main()
