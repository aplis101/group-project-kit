"""Word files for the split: READ FIRST, plus one self-contained page per member. Google Drive opens them as Docs."""
import os
from kit import LABELS

def _doc(lang):
    from docx import Document
    from docx.shared import Cm, Pt
    d = Document(); s = d.sections[0]; s.left_margin = s.right_margin = Cm(2); s.top_margin = s.bottom_margin = Cm(1.8)
    d.styles["Normal"].font.name = "Calibri"; d.styles["Normal"].font.size = Pt(11)
    return d

def _rtl(d):
    from docx.oxml import OxmlElement
    from docx.oxml.ns import qn
    ps = list(d.paragraphs) + [q for t in d.tables for r in t.rows for c in r.cells for q in c.paragraphs]
    for q in ps:
        q._p.get_or_add_pPr().append(OxmlElement("w:bidi"))
        for r in q.runs: r._r.get_or_add_rPr().append(OxmlElement("w:rtl"))
    for t in d.tables: t._tbl.tblPr.append(OxmlElement("w:bidiVisual"))

def _table(d, head, rows):
    from docx.oxml import OxmlElement
    from docx.oxml.ns import qn
    t = d.add_table(rows=1, cols=len(head)); t.style = "Table Grid"
    for c, h in zip(t.rows[0].cells, head):
        c.text = ""; c.paragraphs[0].add_run(h).bold = True
        sh = OxmlElement("w:shd"); sh.set(qn("w:val"), "clear"); sh.set(qn("w:fill"), "DCE8F6"); c._tc.get_or_add_tcPr().append(sh)
    for r in rows:
        for c, v in zip(t.add_row().cells, r): c.text = str(v)
    d.add_paragraph()

def _shared(d, p, L):
    b = p["brief"]
    d.add_heading(L["task"], 2); d.add_paragraph(b["task_text"], style="Intense Quote")
    q = d.add_paragraph(); q.add_run(f'{L["due1"]}: ').bold = True; q.add_run(p.get("due_parts", "-")); q.add_run(f'\n{L["due2"]}: ').bold = True; q.add_run(p.get("due_final", "-"))
    d.add_heading(L["split"], 2)
    _table(d, ["No", L["name"], L["roles"], L["mypart"], L["status"], L["notes"]], [[i, m["name"], m["role"][0], m["part"], m.get("status", L["todo"]), ""] for i, m in enumerate(p["team"].values(), 1)])
    d.add_paragraph(L["statuses"])
    d.add_heading(L["context"], 2)
    for c in b["context"]: d.add_paragraph(c, style="List Bullet")

def _finish(d, p, path):
    if p["lang"] == "ar": _rtl(d)
    d.save(path)

def read_first(p, path):
    L = LABELS[p["lang"]]; d = _doc(p["lang"]); d.add_heading(f'{L["read"]} - {p["task"]}', 1)
    d.add_paragraph(" · ".join(p[k] for k in ("course", "group", "lecturer") if p.get(k))); _shared(d, p, L)
    if p["brief"].get("links"): d.add_heading(L["links"], 2); _table(d, ["No", L["content"], "Link"], [[i, *x] for i, x in enumerate(p["brief"]["links"], 1)])
    d.add_heading(L["rules"], 2)
    for r in p["brief"].get("rules") or L["std_rules"]: d.add_paragraph(r, style="List Number")
    _finish(d, p, path)

def member(p, k, path):
    """Everything one person needs, so nobody has to open a second file."""
    L, m = LABELS[p["lang"]], p["team"][k]; d = _doc(p["lang"])
    d.add_heading(f'{L["mypart"]} {m["name"]} - {m["part"]}', 1)
    d.add_heading(L["question"], 2); d.add_paragraph().add_run(m["question"]).bold = True
    for key in ("cover", "facts", "explain"):
        if m.get(key):
            d.add_heading(L[key], 2)
            for x in m[key]: d.add_paragraph(x, style="List Bullet")
    d.add_heading(L["here"], 2); _table(d, [m["part"]], [["\n\n\n\n"]]); _shared(d, p, L); _finish(d, p, path)
