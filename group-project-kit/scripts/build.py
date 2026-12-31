"""One project.json -> a whole task folder.
  python build.py project.json OUTDIR                everything
  python build.py project.json OUTDIR --only deck    any of: brief,deck,prep
  python build.py project.json --check               checks only
Personal style: ~/.group-project-kit/style.json is applied when it exists (or --style FILE, or "style" in project.json).
"""
import argparse, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.stdout.reconfigure(encoding="utf-8")
from kit import LABELS, previews, render

def strings(x):
    if isinstance(x, str): yield x
    elif isinstance(x, (int, float)) and not isinstance(x, bool): yield str(x)
    elif isinstance(x, dict):
        for k, v in x.items():
            if k not in ("by", "sec", "color", "layout"): yield from strings(v)
    elif isinstance(x, list):
        for v in x: yield from strings(v)

HOME_STYLE = os.path.join(os.path.expanduser("~"), ".group-project-kit", "style.json")
KNOWN = {"primary", "accent", "accent_light", "background", "pace", "hide", "labels", "css_slides", "css_prep"}

def load_style(p, path):
    """Personal file first, then whatever this one project overrides."""
    st = {}
    if path or os.path.exists(HOME_STYLE):
        f = path or HOME_STYLE; st = json.load(open(f, encoding="utf-8")); print("STYLE ", f)
    st = {**st, **p.get("style", {})}
    for k in sorted(set(st) - KNOWN): print("CHECK ", f"unknown style setting: {k}")
    for lang, words in st.get("labels", {}).items(): LABELS.get(lang, {}).update(words)
    return st

NUM = re.compile(r"\d+(?:[.,]\d+)*")

def check(p):
    err, warn = [], []
    if p.get("lang") not in LABELS or (p.get("lang2") and p["lang2"] not in LABELS): err.append(f"lang and lang2 must be one of {', '.join(LABELS)}")
    for k in ("course", "group", "task", "title", "team", "slides", "core", "brief"):
        if not p.get(k): err.append(f"missing: {k}")
    if err: return err, warn
    for k, m in p["team"].items():
        for f in ("name", "role", "role_answer", "part", "question"):
            if not m.get(f): err.append(f"team.{k}: missing {f}")
        if not any(s.get("by") == k for s in p["slides"]): warn.append(f"{k} presents no slide")
    load, pace = {}, p.get("style", {}).get("pace", 2.1)   # comfortable words per second
    for i, s in enumerate(p["slides"], 1):
        if s.get("by") not in p["team"]: err.append(f"slide {i}: 'by' is not a team member"); continue
        if not s.get("say"): err.append(f"slide {i}: no script"); continue
        words = sum(len(r[1].replace("|", " ").split()) for r in s["say"]) + len((s.get("next") or [""])[0].split())
        sec = s.get("sec", 30); load[s["by"]] = round(load.get(s["by"], 0) + max(sec, words / pace))   # the slower of plan and real length
        if words / sec > pace * 1.15: warn.append(f"slide {i}: {words} words in {sec}s is too fast to say calmly (allow about {round(words / pace)}s)")
        if len(s.get("title", "")) > 75 and s["layout"] != "cover": warn.append(f"slide {i}: long title ({len(s['title'])} characters)")
        # A spoken number that appears on no slide and in no shared fact is a mistake or an unsupported claim.
        shown = {n for q in p["slides"] + p.get("appendix", []) for t in strings({a: b for a, b in q.items() if a not in ("say", "know", "ask", "next")}) for n in NUM.findall(t)}
        facts = {n for t in strings([p["brief"], p["team"], p["group"], p["task"]]) for n in NUM.findall(t)}
        lost = sorted({n for r in s["say"] for n in NUM.findall(r[1])} - shown - facts)
        if lost: warn.append(f"slide {i}: spoken numbers not found on the slides or in the shared facts: {', '.join(lost)}")
        if p.get("lang2") and any(len(r) < 3 or not r[2] for r in s["say"]): warn.append(f"slide {i}: script line without a translation")
    total, limit = sum(load.values()), p.get("time_limit")
    if limit and total > limit * 60: warn.append(f"the talk takes {total // 60}:{total % 60:02} minutes but the limit is {limit}. Cut about {round((total - limit * 60) * pace)} words, starting with: {max(load, key=load.get)}")
    if load and max(load.values()) > 2.5 * min(load.values()): warn.append(f"speaking time is uneven (seconds): {load}")
    return err, warn

def main():
    a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    a.add_argument("project"); a.add_argument("outdir", nargs="?"); a.add_argument("--only", default="brief,deck,prep"); a.add_argument("--style"); a.add_argument("--check", action="store_true")
    o = a.parse_args(); p = json.load(open(o.project, encoding="utf-8")); p["style"] = load_style(p, o.style); L = LABELS.get(p.get("lang"), LABELS["en"])
    err, warn = check(p)
    for e in err: print("ERROR ", e)
    for w in warn: print("CHECK ", w)
    if err: sys.exit(1)
    if o.check or not o.outdir: return print("Checks done.")
    out, want = os.path.abspath(o.outdir), o.only.split(","); os.makedirs(out, exist_ok=True); pv = out + " - preview"
    if "brief" in want:
        try: import brief
        except ImportError: brief = None
        room = os.path.join(out, f'04 {L["room_f"]}')
        for d in (f'03 {L["report_f"]}', f'04 {L["room_f"]}', f'05 {L["src_f"]}'): os.makedirs(os.path.join(out, d), exist_ok=True)
        # These files are where people write, so an existing one is never replaced.
        jobs = [(os.path.join(out, f'00 {L["read"]}.docx'), lambda f: brief.read_first(p, f))] + [(os.path.join(room, f'{L["mypart"]} {m["name"].split()[0]}.docx'), lambda f, k=k: brief.member(p, k, f)) for k, m in p["team"].items()]
        for f, fn in jobs:
            if os.path.exists(f): print("KEPT  ", os.path.relpath(f, out), "(already there, not overwritten)"); continue
            try: fn(f)
            except ModuleNotFoundError: sys.exit("The brief needs python-docx: pip install python-docx")
            print("WROTE ", os.path.relpath(f, out))
    for name, label in (("deck", f'01 {L["slides_f"]}'), ("prep", f'02 {L["prep_f"]}')):
        if name not in want: continue
        f = os.path.join(out, label + ".pdf"); over = render(__import__(name).build(p), f)
        print("WROTE ", os.path.relpath(f, out)); previews(f, pv)
        if name == "deck": print("FIX   content runs over on slide " + over if over else "Slides fit." if over == "" else "CHECK  could not measure overflow, look at the previews")

main()
