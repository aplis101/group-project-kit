"""Shared helpers: labels, fonts, colours, text markup, headless browser."""
import base64, glob, html, os, re, shutil, subprocess, sys, tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
FONTS = os.path.join(HERE, "..", "assets", "fonts")
COLORS = ["#1E88E5", "#2E7D32", "#F07D00", "#7B1FA2", "#0B2E59", "#C2185B", "#00838F", "#6D4C41"]

LABELS = {
    "id": dict(presenter="Presenter", appendix="Lampiran", order="Urutan bicara", core="Inti cerita kita", info="Info penting",
               role="Kalau ditanya: apa peranmu?", script="Naskah per slide", idea="Ide", say="Yang diucapkan", meaning="Artinya",
               pause="jeda sebentar", stop="berhenti, satu ide selesai", bold="tebal", stress="tekankan", hand="serahkan ke teman",
               know="Pahami dulu", know2="tidak dibaca, untuk menjawab pertanyaan", ask="Kalau ditanya", sec="detik", minute="menit",
               summary="Seluruh laporan dalam 1 halaman", part="Bagian", content="Isi", qa="Pertanyaan untuk semua anggota", who="Menjawab",
               qa_col="Pertanyaan & jawaban", terms="Istilah penting", term="Istilah", prep="Persiapan presentasi", everyone="Semua",
               read="BACA DULU", task="Tugas (teks asli dari dosen)", links="Link penting", split="Pembagian tugas dan status", name="Nama",
               status="Status", todo="Belum", notes="Catatan", due1="Batas bagian", due2="Batas akhir", rules="Aturan kerja",
               context="Konteks bersama", mypart="Bagian", question="Pertanyaan yang kamu jawab", cover="Yang perlu dibahas",
               facts="Bahan yang sudah siap", explain="Yang harus bisa kamu jelaskan", here="Tulis di sini", roles="Peran",
               statuses="Status: Belum / Sedang / Selesai", slides_f="Slide", prep_f="Persiapan Presentasi", report_f="Laporan",
               room_f="Ruang Kerja", src_f="Sumber",
               std_rules=["Sampai batas bagian, setiap bagian milik orang yang namanya ada di tabel. Mau mengisi bagian orang lain? Minta izin dulu di grup.",
                          "Setelah batas lewat dan bagian masih kosong, siapa saja boleh mengisi. Tulis namamu di kolom Catatan.",
                          "Jangan menimpa tulisan orang lain. Pakai komentar.",
                          "Pakai angka dan istilah dari Konteks bersama, supaya semua bagian cocok saat digabung."]),
    "en": dict(presenter="Presenter", appendix="Appendix", order="Speaking order", core="Our story in short", info="Good to know",
               role="If asked: what was your role?", script="Script by slide", idea="Idea", say="What you say", meaning="Meaning",
               pause="short pause", stop="stop, one idea done", bold="bold", stress="stress it", hand="hand over",
               know="Understand first", know2="not read aloud, helps you answer", ask="If asked", sec="sec", minute="min",
               summary="The whole report on one page", part="Part", content="Content", qa="Questions anyone may get", who="Answers",
               qa_col="Question & answer", terms="Key terms", term="Term", prep="Presentation prep", everyone="Everyone",
               read="READ FIRST", task="The task (original wording)", links="Links", split="Who does what", name="Name",
               status="Status", todo="Not started", notes="Notes", due1="Parts due", due2="Final deadline", rules="Working rules",
               context="Shared context", mypart="Part", question="The question you answer", cover="What to cover",
               facts="Material that is ready", explain="What you must be able to explain", here="Write here", roles="Role",
               statuses="Status: Not started / In progress / Done", slides_f="Slides", prep_f="Presentation Prep", report_f="Report",
               room_f="Workroom", src_f="Sources",
               std_rules=["Until the parts deadline, each part belongs to the person named in the table. Ask in the group before filling someone else's part.",
                          "If the deadline has passed and a part is still empty, anyone may fill it. Put your name in the Notes column.",
                          "Do not overwrite other people's text. Leave a comment instead.",
                          "Use the numbers and terms in the shared context, so the parts still match when they are merged."]),
    "ar": dict(presenter="المقدّم", appendix="ملحق", order="ترتيب الكلام", core="خلاصة قصتنا", info="معلومات مهمة",
               role="إذا سُئلت: ما دورك؟", script="النص لكل شريحة", idea="الفكرة", say="ما تقوله", meaning="المعنى بالعربية",
               pause="وقفة قصيرة", stop="قف، انتهت الفكرة", bold="العريض", stress="شدّد عليه", hand="سلّم الكلام لزميلك",
               know="افهم أولاً", know2="ليس للقراءة، بل للإجابة إذا سُئلت", ask="إذا سُئلت", sec="ثانية", minute="دقائق",
               summary="التقرير كله في صفحة", part="القسم", content="المحتوى", qa="أسئلة قد تأتي لأي شخص", who="يجيب",
               qa_col="السؤال والجواب", terms="المصطلحات المهمة", term="المصطلح", prep="ملف الاستعداد للعرض", everyone="الجميع",
               read="اقرأ أولاً", task="المطلوب (النص الأصلي)", links="الروابط", split="توزيع العمل والحالة", name="الاسم",
               status="الحالة", todo="لم يبدأ", notes="ملاحظات", due1="موعد الأجزاء", due2="الموعد النهائي", rules="قواعد العمل",
               context="السياق المشترك", mypart="جزء", question="السؤال الذي تجيب عنه", cover="ما الذي تغطّيه",
               facts="مادة جاهزة لك", explain="ما يجب أن تستطيع شرحه", here="اكتب هنا", roles="الدور",
               statuses="الحالة: لم يبدأ / جارٍ / تم", slides_f="العرض", prep_f="ملف الاستعداد", report_f="التقرير",
               room_f="مساحة العمل", src_f="المصادر",
               std_rules=["حتى موعد الأجزاء، كل جزء لصاحبه المذكور في الجدول. استأذن في المجموعة قبل أن تملأ جزء غيرك.",
                          "إذا مضى الموعد وبقي جزء فارغاً، فلأي عضو أن يملأه ويكتب اسمه في الملاحظات.",
                          "لا تكتب فوق نص غيرك، بل اترك تعليقاً.",
                          "استعمل الأرقام والمصطلحات الموجودة في السياق المشترك حتى تتطابق الأجزاء عند الدمج."]),
}

def direction(lang): return "rtl" if lang == "ar" else "ltr"

def font_css():
    def face(fam, f, w):
        b = base64.b64encode(open(os.path.join(FONTS, f + ".woff2"), "rb").read()).decode()
        return f"@font-face{{font-family:'{fam}';font-weight:{w};src:url(data:font/woff2;base64,{b}) format('woff2')}}"
    return "".join([face("PJ", f"pj{w}", w) for w in (400, 600, 700, 800)] + [face("PlexAr", f"ar{w}", w) for w in (400, 600, 700)])

def tx(s):
    """Escape, then **bold**."""
    return re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", html.escape(str(s or ""), quote=False))

def themed(css, st, extra):
    """Apply a personal style: main colour, accent colour, slide background, extra CSS."""
    for old, key in (("#0B2E59", "primary"), ("#123f78", "primary"), ("#F07D00", "accent"), ("#ffb055", "accent_light"), ("#F6F8FB", "background")):
        if st.get(key): css = css.replace(old, st[key])
    return css + st.get(extra, "")

def colors(p):
    out = {}
    for i, (k, m) in enumerate(p["team"].items()): out[k] = m.get("color") or COLORS[i % len(COLORS)]
    return out

def browser():
    env = os.environ.get("KIT_BROWSER")
    if env: return env
    for n in ("google-chrome", "google-chrome-stable", "chromium", "chromium-browser", "chrome", "msedge", "microsoft-edge"):
        if shutil.which(n): return shutil.which(n)
    home, pf = os.path.expanduser("~"), [os.environ.get(k, "") for k in ("PROGRAMFILES", "PROGRAMFILES(X86)", "LOCALAPPDATA")]
    c = [os.path.join(b, *t) for b in pf if b for t in (("Google", "Chrome", "Application", "chrome.exe"), ("Microsoft", "Edge", "Application", "msedge.exe"))]
    c += ["/Applications/Google Chrome.app/Contents/MacOS/Google Chrome", "/Applications/Microsoft Edge.app/Contents/MacOS/Microsoft Edge"]
    c += sorted(glob.glob(home + "/.cache/ms-playwright/chromium-*/chrome-linux*/chrome"), reverse=True) + sorted(glob.glob("/opt/pw-browsers/chromium-*/chrome-linux*/chrome"), reverse=True)
    for x in c:
        if os.path.exists(x): return x
    sys.exit("No Chrome, Edge or Chromium found. Install one, or set KIT_BROWSER to its path.")

def _run(args, url):
    # A throwaway profile, so an open browser window is never touched.
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as prof:
        cmd = [browser(), "--headless=new", "--disable-gpu", "--no-first-run", "--disable-extensions", f"--user-data-dir={prof}"]
        if sys.platform.startswith("linux"): cmd.append("--no-sandbox")
        return subprocess.run(cmd + args + [url], capture_output=True, timeout=120)

def render(html_text, pdf):
    """HTML -> PDF. Returns the page's data-over attribute (overflow report)."""
    pdf = os.path.abspath(pdf)
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as d:
        h = os.path.join(d, "page.html"); open(h, "w", encoding="utf-8").write(html_text)
        url = "file:///" + h.replace("\\", "/").lstrip("/")
        if os.path.exists(pdf): os.remove(pdf)
        r = _run(["--no-pdf-header-footer", "--virtual-time-budget=4000", f"--print-to-pdf={pdf}"], url)
        if not os.path.exists(pdf): sys.exit("The browser did not write the PDF:\n" + r.stderr.decode("utf-8", "ignore")[-800:])
        dom = _run(["--window-size=1600,900", "--virtual-time-budget=4000", "--dump-dom"], url).stdout.decode("utf-8", "ignore")
    m = re.search(r'data-over="([^"]*)"', dom)
    return html.unescape(m[1]) if m else None

def previews(pdf, folder):
    try: import fitz
    except ImportError: return print("  (pip install pymupdf to also get PNG previews)")
    os.makedirs(folder, exist_ok=True)
    stem = os.path.splitext(os.path.basename(pdf))[0]
    for i, pg in enumerate(fitz.open(pdf), 1): pg.get_pixmap(dpi=96 if pg.rect.width > 900 else 110).save(os.path.join(folder, f"{stem} - {i:02}.png"))
