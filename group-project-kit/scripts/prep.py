"""Presentation prep: one landscape A4 PDF, main language beside the second language."""
from kit import *

def say(t, last=False):
    """| = short pause, *x* = stress, final red square = idea finished."""
    t = re.sub(r"\*(.+?)\*", r"<b>\1</b>", html.escape(t, quote=False)).replace("|", '<i class="jd"></i>')
    if last: return t
    head, _, tail = t.rpartition(" ")   # keep the red square on the same line as the last word
    return f'{head} <span class="nw">{tail}<i class="st"></i></span>'

CSS = '''@page{size:A4 landscape;margin:11mm}*{box-sizing:border-box}html{-webkit-print-color-adjust:exact;print-color-adjust:exact}body{margin:0;font-family:'PJ','PlexAr','Segoe UI',sans-serif;color:#1d2733;font-size:13px;line-height:1.42}[lang=ar]{font-family:'PlexAr','PJ',sans-serif}
.top{background:#0B2E59;color:#fff;border-radius:10px;padding:14px 18px;display:flex;justify-content:space-between;align-items:center;gap:20px}h1{font-size:20px;margin:0}.x{font-size:12px;color:#c9d8ee}.k{background:#F07D00;border-radius:8px;padding:8px 14px;font-weight:700;text-align:center;white-space:nowrap}.k small{display:block}
h2{font-size:15px;color:#0B2E59;border-bottom:2px solid #F5A54A;padding-bottom:3px;margin:14px 0 7px;display:flex;justify-content:space-between;break-after:avoid}h2 span{color:#F07D00}.pb{break-before:page;margin-top:0}
.flow{background:#FFF4E5;border-radius:8px;padding:9px 12px;display:flex;gap:9px;align-items:center;flex-wrap:wrap}.ord{text-align:center}.ord small{display:block;font-size:10.5px;color:#5B6B7F}.chip{display:inline-block;color:#fff;border-radius:20px;padding:2px 11px;font-weight:700;font-size:12px;white-space:nowrap}.a{color:#F07D00;font-weight:800}[dir=rtl] .a{transform:scaleX(-1)}
.g2{display:grid;grid-template-columns:1fr 1.05fr;gap:18px}.core{background:#EEF4FB;border-inline-start:4px solid #1E88E5;border-radius:6px;padding:8px 12px;margin-bottom:6px}
table{border-collapse:collapse;width:100%}td,th{padding:5px 9px;border-bottom:1px solid #dfe6ee;text-align:start;vertical-align:middle}th{background:#0B2E59;color:#fff;font-size:12px}thead{display:table-header-group}tr{break-inside:avoid}.who{width:110px}.b{font-weight:700}
.l2{width:41%}.nw{white-space:nowrap}
.leg{display:flex;gap:24px;flex-wrap:wrap;background:#F3F6FA;border-radius:8px;padding:7px 12px;margin-bottom:7px;font-size:12px}.leg em{font-style:normal;color:#5B6B7F}
i.jd{display:inline-block;width:3px;height:13px;border-radius:2px;background:#F5A54A;margin:0 4px;vertical-align:-2px}i.st{display:inline-block;width:11px;height:11px;border-radius:3px;background:#C62828;margin-inline-start:6px;vertical-align:-1px}
.nk tbody{break-inside:avoid;border-inline-start:5px solid var(--c)}.nk td.n{width:100px;text-align:center;font-size:24px;font-weight:800;color:var(--c);vertical-align:top}.nk td.n small{display:block;font-size:11px;color:#5B6B7F;font-weight:400}.lb{width:104px;color:#a65a00;font-weight:700;font-size:12px}.say{font-size:14px}.go td{color:#F07D00;font-weight:700}
.nk td.ph{background:#FFF9EA}.nk td.qa{background:#EEF4FB}.pt{display:flex;gap:8px;font-weight:800;color:#a65a00}.pt small{font-weight:600;color:#1E88E5}.pt span{margin-inline-start:auto}.qa .pt{color:#0B2E59}
.r3{display:grid;grid-template-columns:104px 1fr 43%;gap:10px;padding:4px 0;border-top:1px solid #f0e3c4}.r2{display:grid;grid-template-columns:1fr 43%;gap:14px;padding:4px 0;border-top:1px solid #d3e1f1}.one .r3{grid-template-columns:104px 1fr}.one .r2{grid-template-columns:1fr}'''

def build(p):
    a, b = p["lang"], p.get("lang2"); A, B = LABELS[a], LABELS.get(b, {})
    col, W = colors(p), p["team"]
    hide = set(p.get("style", {}).get("hide", []))   # any of: summary, qa, terms, know, ask
    p = {k: v for k, v in p.items() if k not in hide}
    first = lambda k: tx(W[k].get("short") or W[k]["name"].split()[0])
    chip = lambda k: f'<span class="chip" style="background:{col.get(k, "#5B6B7F")}">{first(k) if k in W else A["everyone"]}</span>'
    sec = lambda t: f'<div lang="{b}" dir="{direction(b)}">{t}</div>' if b else ""
    td2 = lambda t: f'<td class="l2">{sec(t)}</td>' if b else ""
    h2 = lambda k, c="": f'<h2 class="{c}">{A[k]}' + (f'<span lang="{b}" dir="{direction(b)}">{B[k]}</span>' if b else "") + "</h2>"
    g = lambda x, i: x[i] if len(x) > i else ""
    order = '<span class="a">➜</span>'.join(f'<span class="ord">{chip(s["by"])}<small>slide {i}</small></span>' for i, s in enumerate(p["slides"], 1))
    total = sum(s.get("sec", 30) for s in p["slides"]) / 60
    o = [f'<div class="top"><div><h1>{A["prep"]} · {tx(p["title"])}</h1><div class="x">{" · ".join(tx(p[k]) for k in ("course", "group", "lecturer") if p.get(k))}</div></div><div class="k">{tx(p.get("when"))}<small>{len(p["slides"])} slide, ±{total:.0f} {A["minute"]}</small></div></div>',
         h2("order"), f'<div class="flow">{order}</div>', '<div class="g2"><div>', h2("core"),
         '<div class="core">' + "<br>".join(f"<b>{tx(x[0])}:</b> {tx(x[1])}" for x in p["core"]) + "</div>", sec(" ".join(tx(g(x, 2)) for x in p["core"])), "</div><div>",
         h2("info"), "<table>" + "".join(f"<tr><td>{tx(x[0])}</td>{td2(tx(g(x, 1)))}</tr>" for x in p.get("info", [])) + "</table></div></div>",
         h2("role"), "<table>" + "".join(f'<tr><td class="who">{chip(k)}</td><td class="b">{tx(m["role_answer"][0])}</td>{td2(tx(g(m["role_answer"], 1)))}</tr>' for k, m in W.items()) + "</table>",
         h2("script", "pb")]
    leg = lambda i, k: f'<span>{i} {A[k]} <em lang="{b}">{B.get(k, "")}</em></span>'
    o.append(f'<div class="leg">{leg("<i class=jd></i>", "pause")}{leg("<i class=st></i>", "stop")}{leg("<b>" + A["bold"] + "</b> =", "stress")}{leg("<b class=a>➜</b>", "hand")}</div>')
    body = ""
    for i, s in enumerate(p["slides"], 1):
        rows = list(s["say"]); know, ask = [[] if k in hide else s.get(k, []) for k in ("know", "ask")]
        nx = s.get("next"); n = len(rows) + bool(nx) + bool(know) + bool(ask)
        t = ""
        for j, r in enumerate(rows):
            t += "<tr>" + (f'<td class="n" rowspan="{n}">{i}<div>{chip(s["by"])}</div><small>±{s.get("sec", 30)} {A["sec"]}</small></td>' if j == 0 else "")
            t += f'<td class="lb">{tx(r[0])}</td><td class="say">{say(r[1])}</td>{td2(tx(g(r, 2)))}</tr>'
        if nx: t += f'<tr class="go"><td class="lb a">➜</td><td class="say">{say(nx[0], True)}</td>{td2(tx(g(nx, 1)))}</tr>'
        head = lambda k, x="": f'<div class="pt">{A[k]} <small>{x}</small>' + (f'<span lang="{b}">{B[k]}</span>' if b else "") + "</div>"
        if know: t += f'<tr><td class="ph" colspan="3">{head("know", A["know2"])}' + "".join(f'<div class="r3"><b>{tx(x[0])}</b><span>{tx(x[1])}</span>{sec(tx(g(x, 2)))}</div>' for x in know) + "</td></tr>"
        if ask: t += f'<tr><td class="qa" colspan="3">{head("ask")}' + "".join(f'<div class="r2"><span><b>{tx(x[0])}</b><br>{tx(x[1])}</span>{sec(f"<b>{tx(g(x, 2))}</b><br>{tx(g(x, 3))}")}</div>' for x in ask) + "</td></tr>"
        body += f'<tbody style="--c:{col[s["by"]]}">{t}</tbody>'
    m2 = f"<th lang={b} dir={direction(b)}>{B['meaning'] if b == 'ar' else {'en': 'In English', 'id': 'Bahasa Indonesia'}.get(b)}</th>" if b else ""
    o.append(f'<table class="nk"><thead><tr><th>#</th><th>{A["idea"]}</th><th>{A["say"]}</th>{m2}</tr></thead>{body}</table>')
    if p.get("summary"): o += [h2("summary", "pb"), f'<table><tr><th>{A["part"]}</th><th>{A["content"]}</th>{m2}</tr>' + "".join(f'<tr><td class="b who">{tx(x[0])}</td><td>{tx(x[1])}</td>{td2(tx(g(x, 2)))}</tr>' for x in p["summary"]) + "</table>"]
    if p.get("qa"): o += [h2("qa"), f'<table><tr><th>{A["who"]}</th><th>{A["qa_col"]}</th>{m2}</tr>' + "".join(f'<tr><td class="who">{chip(x[0])}</td><td><b>{tx(x[1])}</b><br>{tx(x[2])}</td>{td2(f"<b>{tx(g(x, 3))}</b><br>{tx(g(x, 4))}")}</tr>' for x in p["qa"]) + "</table>"]
    if p.get("terms"): o += [h2("terms"), f'<table><tr><th>{A["term"]}</th><th>{A["content"]}</th>{m2}</tr>' + "".join(f'<tr><td class="b who">{tx(x[0])}</td><td>{tx(x[1])}</td>{td2(tx(g(x, 2)))}</tr>' for x in p["terms"]) + "</table>"]
    return f'<!doctype html><html lang="{a}" dir="{direction(a)}"><head><meta charset="utf-8"><title>{tx(A["prep"])}</title><style>{font_css()}{themed(CSS, p.get("style", {}), "css_prep")}</style></head><body class="{"" if b else "one"}">{"".join(o)}</body></html>'
