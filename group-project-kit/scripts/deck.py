"""Slides: 1600x900 static PDF. One function per layout."""
from kit import *

def _cards(items, cls="b3"):
    return f'<div class="{cls}">' + "".join(f'<div><b>{tx(c["t"])}</b>{tx(c.get("d"))}</div>' for c in items) + "</div>" if items else ""

def cover(s, p):
    v = s.get("visual"); vis = ""
    if v:
        side = lambda x, c: f'<div class="ph"><small>{tx(x["label"])}</small><em class="{c}">{tx(x["big"])}</em><span>{tx(x.get("note"))}</span></div>'
        vis = f'<div class="mk">{side(v["left"], "bad")}<div class="ne">{tx(v.get("sign", "→"))}</div>{side(v["right"], "good")}<p>{tx(v.get("caption"))}</p></div>'
    col = colors(p); by = {}
    for i, x in enumerate(p["slides"], 1): by.setdefault(x["by"], []).append(str(i))
    team = "".join(f'<div style="border-color:{col[k]}"><b>{tx(m["name"])}</b>{tx(m["role"][0])}<small>slide {", ".join(by.get(k, ["-"]))}</small></div>' for k, m in p["team"].items())
    title = re.sub(r"\*\*(.+?)\*\*", r'<span class="o">\1</span>', html.escape(s["title"], quote=False))
    return f'<div class="c1{"" if v else " solo"}"><div><div class="kicker">{tx(s.get("kicker"))}</div><h1>{title}</h1><p class="sub">{tx(s.get("sub")).replace(chr(10), "<br>")}</p></div>{vis}</div><div class="tr" style="grid-template-columns:repeat({len(p["team"])},1fr)">{team}</div>'

def flow(s, p):
    out = []
    for i, n in enumerate(s["nodes"]):
        if i: out.append(f'<div class="aw"><span>➜</span>{f"<i>{n["mark"]}</i>" if n.get("mark") else ""}</div>')
        marks = "<u>" + "".join(f"<i>{m}</i>" for m in n["marks"]) + "</u>" if n.get("marks") else ""
        out.append(f'<div class="nd{" k" if n.get("key") else ""}">{tx(n["t"])}<small>{tx(n.get("d"))}</small>{marks}</div>')
    cards = "".join(f'<div><i>{c.get("mark", i)}</i><b>{tx(c["t"])}</b>{tx(c.get("d"))}</div>' for i, c in enumerate(s.get("cards", []), 1))
    return f'<div class="fl">{"".join(out)}</div><div class="pb" style="grid-template-columns:repeat({max(1, len(s.get("cards", [])))},1fr)">{cards}</div>'

def stats(s, p):
    it = "".join(f'<div class="{x.get("tone", "")}"><em>{tx(x["v"])}</em><b>{tx(x["t"])}</b>{tx(x.get("d"))}</div>' for x in s["items"])
    bars = ""
    if s.get("bars"):
        top = max(b["value"] for b in s["bars"])
        bars = '<div class="bars">' + (f'<h3>{tx(s["bars_title"])}</h3>' if s.get("bars_title") else "") + "".join(
            f'<div><span>{tx(b["label"])}</span><u><i class="{b.get("tone", "")}" style="width:{b["value"] / top * 100:.1f}%"></i></u><b>{tx(b.get("show", b["value"]))}</b></div>' for b in s["bars"]) + "</div>"
    return f'<div class="st" style="grid-template-columns:repeat({len(s["items"])},1fr)">{it}</div>{bars}{_cards(s.get("cards"))}'

def table(s, p):
    h = "".join(f"<th>{tx(c)}</th>" for c in s["cols"])
    b = "".join("<tr>" + "".join(f'<td{" class=id" if i == 0 else ""}>{tx(c)}</td>' for i, c in enumerate(r)) + "</tr>" for r in s["rows"])
    return f'<table class="{"small" if len(s["rows"]) > 7 else ""}"><tr>{h}</tr>{b}</table>{_cards(s.get("cards"))}'

def options(s, p):
    n = len(s["items"]); w = " ".join("1.45fr" if x.get("pick") else "1fr" for x in s["items"])
    it = "".join(f'<div class="{"pick" if x.get("pick") else ""}"><b>{tx(x["t"])}</b><ul>' + "".join(f"<li>{tx(d)}</li>" for d in x["d"]) + "</ul></div>" for x in s["items"])
    return f'<div class="al" style="grid-template-columns:{w}">{it}</div>{_cards(s.get("cards"))}'

def plan(s, p):
    ph = "".join(f'<div><b>{tx(x["t"])}</b>{tx(x["d"])}</div>' for x in s["phases"])
    t = table(dict(cols=s["cols"], rows=s["rows"]), p) if s.get("rows") else ""
    return f'<div class="tm">{ph}</div>{t}{_cards(s.get("cards"))}' + (f'<div class="end">{tx(s["end"])}</div>' if s.get("end") else "")

LAYOUTS = dict(cover=cover, flow=flow, stats=stats, table=table, options=options, plan=plan, html=lambda s, p: s["html"])

CSS = '''@page{size:1600px 900px;margin:0}
:root{--n:#0B2E59;--o:#F07D00;--b:#1E88E5;--g:#5B6B7F}*{box-sizing:border-box}html,body{margin:0;-webkit-print-color-adjust:exact;print-color-adjust:exact}
body{font-family:'PJ','PlexAr','Segoe UI',sans-serif;color:#1d2733}[lang=ar] body{font-family:'PlexAr','PJ',sans-serif}
.s{width:1600px;height:900px;position:relative;overflow:hidden;padding:70px 80px 60px;background:#F6F8FB;break-after:page;display:flex;flex-direction:column}.s:last-child{break-after:auto}
.s.dark{background:linear-gradient(135deg,#0B2E59,#123f78 60%,#0B2E59);color:#fff}
.body{flex:1;min-height:0;display:flex;flex-direction:column;justify-content:center;padding:24px 0 10px}.dark .body{justify-content:flex-start;padding:0}.fit{display:flex;flex-direction:column;gap:28px}
.badge{position:absolute;top:30px;inset-inline-end:60px;color:#fff;font-size:18px;padding:7px 18px;border-radius:30px}
.foot{position:absolute;bottom:20px;left:80px;right:60px;font-size:15px;color:var(--g);display:flex;justify-content:space-between}.dark .foot{color:#9fb6d6}
h2{font-size:44px;line-height:1.2;margin:14px 0 0;color:var(--n);font-weight:800;letter-spacing:-.5px}[lang=ar] h2,[lang=ar] h1{letter-spacing:0}h3{font-size:23px;color:var(--o);margin:0 0 12px}i{font-style:normal}
.o{color:#ffb055}.kicker{font-size:20px;color:#ffd29a;letter-spacing:1px;text-transform:uppercase;margin:30px 0 18px}[lang=ar] .kicker{letter-spacing:0}
h1{font-size:62px;line-height:1.14;margin:0 0 30px;font-weight:800}.sub{font-size:28px;line-height:1.55;color:#d4e2f5;margin:0}.sub b{color:#fff}
.c1{display:grid;grid-template-columns:1fr 600px;gap:50px;align-items:center;margin-top:20px}.c1.solo{grid-template-columns:1fr}
.mk{display:grid;grid-template-columns:1fr 60px 1fr;align-items:center;margin-top:40px}.ph{background:#fff;color:#1d2733;border-radius:24px;padding:28px 12px;text-align:center;font-size:21px}.ph small{display:block;font-size:21px;font-weight:700;color:var(--g)}
.ph em{display:block;font-style:normal;font-size:132px;line-height:1.2;font-weight:800}.good{color:#2E7D32}.bad{color:#C62828}.ne{text-align:center;font-size:54px;font-weight:800;color:#ffb055}[dir=rtl] .ne{transform:scaleX(-1)}.mk p{grid-column:1/4;text-align:center;color:#c9d8ee;font-size:19px}
.tr{position:absolute;left:80px;right:80px;bottom:70px;display:grid;gap:14px}.tr>div{background:rgba(255,255,255,.1);border-top:7px solid;border-radius:12px;padding:14px 16px;font-size:18px;line-height:1.4;color:#d4e2f5}.tr b{display:block;color:#fff;font-size:21px}.tr small{display:block;font-size:16px;color:#ffd29a}
.fl{display:flex;align-items:stretch;margin-top:18px}.aw{align-self:center}.nd{flex:1;display:flex;flex-direction:column;justify-content:center;background:#fff;border:3px solid #cfdcec;border-radius:16px;padding:40px 14px;text-align:center;font-size:27px;font-weight:800;color:var(--n)}
.nd small{display:block;font-size:20px;color:var(--g);font-weight:600;margin-top:6px}.nd.k{background:var(--n);color:#fff;border-color:var(--n)}.nd.k small{color:#c9d8ee}
.aw{width:92px;text-align:center;font-size:38px;color:var(--o);position:relative;line-height:1}[dir=rtl] .aw span{display:inline-block;transform:scaleX(-1)}.aw i{position:absolute;top:-34px;left:29px}
.nd{position:relative}.nd u{position:absolute;top:-19px;left:0;right:0;text-decoration:none}.nd u i{margin:0 3px}.aw i,.pb i,.nd u i{display:inline-block;width:34px;height:34px;border-radius:50%;background:#C62828;color:#fff;font-size:19px;font-weight:800;line-height:34px;text-align:center}
.pb{display:grid;gap:20px}.pb>div{background:#fff;border-top:8px solid #C62828;border-radius:14px;padding:28px 26px;font-size:24px;line-height:1.5;box-shadow:0 6px 18px rgba(11,46,89,.08)}.pb b{display:block;font-size:30px;color:var(--n);margin:16px 0 10px;line-height:1.25}
.st{display:grid;gap:20px}.st>div{background:#fff;border-top:8px solid var(--n);border-radius:14px;padding:24px 26px;font-size:21px;line-height:1.45;color:var(--g);box-shadow:0 6px 18px rgba(11,46,89,.08)}.st em{display:block;font-style:normal;font-size:62px;font-weight:800;line-height:1.15;color:var(--n)}.st b{display:block;font-size:24px;color:var(--n)}
.st .bad{border-color:#C62828;color:var(--g)}.st .bad em{color:#C62828}.st .good{border-color:#2E7D32;color:var(--g)}.st .good em{color:#2E7D32}
.bars{background:#fff;border-radius:14px;padding:24px 28px}.bars>div{display:grid;grid-template-columns:330px 1fr 150px;gap:18px;align-items:center;font-size:22px;margin:10px 0}.bars u{background:#e9eef5;border-radius:8px;height:34px;display:block;text-decoration:none}.bars i{display:block;height:34px;border-radius:8px;background:var(--n)}.bars i.bad{background:#C62828}.bars i.good{background:#2E7D32}
table{border-collapse:collapse;width:100%}th{background:var(--n);color:#fff;font-size:20px;padding:13px 14px;text-align:start}td{background:#fff;border-bottom:1px solid #e3e8ef;padding:16px 14px;font-size:23px;vertical-align:middle;line-height:1.35}td.id{font-weight:800;color:var(--n)}.small td{font-size:18px;padding:10px}
.b3{display:flex;gap:20px}.b3>div{flex:1;background:#fff;border-inline-start:7px solid var(--o);border-radius:12px;padding:20px 22px;font-size:22px;line-height:1.45}.b3 b{display:block;font-size:23px;color:var(--n);margin-bottom:4px}
.al{display:grid;gap:20px}.al>div{background:#fff;border-radius:14px;padding:26px 28px;font-size:23px;line-height:1.45;color:var(--g);border:2px solid #dbe4ee}.al>div>b{display:block;font-size:28px;color:var(--n);margin-bottom:8px}.al ul{margin:0;padding-inline-start:24px}.al li{margin:7px 0}.al .pick{border:4px solid var(--o);color:#1d2733}.al .pick>b{color:var(--o)}
.tm{display:flex;gap:16px}.tm>div{flex:1;background:var(--b);color:#fff;border-radius:14px;padding:24px;font-size:22px;line-height:1.5}.tm>div:nth-child(2){background:#0D47A1}.tm>div:nth-child(n+3){background:var(--n)}.tm b{display:block;font-size:26px;margin-bottom:6px}
.end{background:var(--n);color:#fff;border-radius:14px;padding:20px 28px;font-size:26px}.end b{color:#ffb055}'''

# Enlarges short slides (up to 1.4x) so they fill the page, then reports any that still run over.
JS = '''document.fonts.ready.then(()=>{const o=[];document.querySelectorAll('.s:not(.dark) .fit').forEach(f=>{const b=f.parentElement,H=b.clientHeight-34;for(let z=1.4;z>=1;z-=.04){f.style.zoom=z;if(f.getBoundingClientRect().height<=H&&f.scrollWidth<=f.clientWidth+1)break}});document.querySelectorAll('.s').forEach((s,i)=>{const r=s.getBoundingClientRect();let b=0,x=0;
s.querySelectorAll('.body *').forEach(e=>{const q=e.getBoundingClientRect();if(!q.width)return;b=Math.max(b,q.bottom-r.top);x=Math.max(x,q.right-r.left,r.right-q.left)});if(b>862||x>1545)o.push(`${i+1}: bottom ${Math.round(b)}/862, side ${Math.round(x)}/1545`)});
document.documentElement.setAttribute('data-over',o.join(' | '))})'''

def build(p):
    L, col, n = LABELS[p["lang"]], colors(p), len(p["slides"])
    tag = " · ".join(tx(p[k]) for k in ("course", "group", "task") if p.get(k)); out = []
    for i, s in enumerate(p["slides"] + p.get("appendix", []), 1):
        app = i > n; dark = s["layout"] == "cover"
        badge = L["appendix"] if app else f'{L["presenter"]}: <b>{tx(p["team"][s["by"]]["name"])}</b>'
        body = ("" if dark else f'<h2>{tx(s["title"])}</h2>') + f'<div class="body"><div class="fit">{LAYOUTS[s["layout"]](s, p)}</div></div>'
        out.append(f'<section class="s{" dark" if dark else ""}"><div class="badge" style="background:{"#5B6B7F" if app else col[s["by"]]}">{badge}</div>{body}<div class="foot"><span>{tag}</span><span>{L["appendix"] if app else f"{i}/{n}"}</span></div></section>')
    return f'<!doctype html><html lang="{p["lang"]}" dir="{direction(p["lang"])}"><head><meta charset="utf-8"><title>{tx(p["task"])}</title><style>{font_css()}{themed(CSS, p.get("style", {}), "css_slides")}</style></head><body>{"".join(out)}<script>{JS}</script></body></html>'
