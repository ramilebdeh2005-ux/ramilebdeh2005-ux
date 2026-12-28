"""Draw the animated pictures of the profile README.

    uv run --no-project --with uharfbuzz --with fonttools --with brotli python tools/art.py

Letters are drawn as outlines (each glyph stored once per file), so every visitor sees the same
type. Movement stops for people who ask their system for less motion.
"""

import functools
import io
import json
import math
import random
from pathlib import Path

import uharfbuzz as hb
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "assets"
INK, SOFT, DIM = "#fbf4f1", "#cfc6c8", "#9d9398"
GOLD, PALE = "#c8a26a", "#ecd9b4"  # the banners; each project keeps its own colour
METAL = "url(#au)"

GLYPHS: dict[str, str] = {}  # the picture being drawn


class Font:
    def __init__(self, key, file, **axes):
        f = TTFont(ROOT / "tools/fonts" / file)
        f = instantiateVariableFont(f, axes)
        f.flavor = None
        data = io.BytesIO()
        f.save(data)
        self.key, self.f, self.h = key, f, hb.Font(hb.Face(data.getvalue()))
        self.em, self.set, self.order = f["head"].unitsPerEm, f.getGlyphSet(), f.getGlyphOrder()

    @functools.lru_cache(None)
    def shape(self, text):
        b = hb.Buffer()
        b.add_str(text)
        b.guess_segment_properties()
        hb.shape(self.h, b)
        return [(g.codepoint, p.x_advance, p.x_offset, p.y_offset) for g, p in zip(b.glyph_infos, b.glyph_positions)]

    def width(self, text, size, track=0):
        return sum(a for _, a, _, _ in self.shape(text)) * size / self.em + track * len(text)

    def __call__(self, text, x, y, size, fill=INK, anchor="start", track=0, attrs=""):
        k = size / self.em
        x -= {"start": 0, "middle": 0.5, "end": 1}[anchor] * self.width(text, size, track)
        pen, out = 0, []
        for g, adv, dx, dy in self.shape(text):
            name = f"{self.key}{g}"
            if name not in GLYPHS:
                p = SVGPathPen(self.set, ntos=lambda v: str(round(v)))
                self.set[self.order[g]].draw(p)
                GLYPHS[name] = p.getCommands()
            if GLYPHS[name]:
                out.append(f'<use href="#{name}" x="{round(pen + dx)}"{f" y={chr(34)}{round(dy)}{chr(34)}" if dy else ""}/>')
            pen += adv + track / k
        return f'<g fill="{fill}" transform="translate({x:.1f} {y:.1f}) scale({k:.4f} {-k:.4f})" {attrs}>{"".join(out)}</g>'

    def lines(self, text, width, size):
        rows = [""]
        for w in text.split():
            joined = f"{rows[-1]} {w}".strip()
            if self.width(joined, size) > width:
                rows.append(w)
            else:
                rows[-1] = joined
        return rows


black = Font("a", "archivo.woff2", wght=800, wdth=114)
bold = Font("b", "archivo.woff2", wght=680, wdth=102)
body = Font("c", "archivo.woff2", wght=430, wdth=100)
naskh = Font("n", "naskh.woff2", wght=600)

CSS = """.f{stroke-dasharray:7 9;animation:f 1.6s linear infinite}@keyframes f{to{stroke-dashoffset:-32}}
.b{animation:b 3.2s ease-in-out infinite}@keyframes b{50%{opacity:.35}}
.s{animation:s var(--t,8s) linear infinite;animation-delay:var(--d,0s)}@keyframes s{0%{opacity:0}4%,82%{opacity:1}90%,100%{opacity:0}}
.w{animation:w var(--t,8s) linear infinite;animation-delay:var(--d,0s)}@keyframes w{0%,30%,100%{opacity:1}15%{opacity:.35}}
@media(prefers-reduced-motion:reduce){.f,.b,.s,.w,.x{animation:none!important;opacity:1}.m{display:none}}"""


def rect(x, y, w, h, fill, r=0, o=None, stroke=None, sw=1.5, attrs=""):
    s = f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" fill="{fill}"'
    s += f' rx="{r}"' if r else ""
    s += f' opacity="{o}"' if o is not None else ""
    s += f' stroke="{stroke}" stroke-width="{sw}"' if stroke else ""
    return s + f" {attrs}/>"


def wire(d, c, sw=2.2, flow=True, head=True):
    return f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{sw}" stroke-opacity=".8"{" class=" + chr(34) + "f" + chr(34) if flow else ""}{" marker-end=" + chr(34) + "url(#h)" + chr(34) if head else ""}/>'


def pulse(d, c, seconds, begin=0.0, r=5):
    return f'<circle class="m" r="{r}" fill="{c}"><animateMotion dur="{seconds}s" begin="-{begin}s" repeatCount="indefinite" path="{d}"/></circle>'


def at(delay, total, inner, cls="s"):
    return f'<g class="{cls}" style="--t:{total}s;--d:{delay}s">{inner}</g>'


def save(name, w, h, art, label, accent=GOLD, extra=""):
    glyphs = "".join(f'<path id="{k}" d="{v}"/>' for k, v in GLYPHS.items() if v)
    head = f'<linearGradient id="au" x1="0" y1="0" x2="1" y2="1"><stop stop-color="#f6e7c8"/><stop offset=".38" stop-color="#cfa873"/><stop offset=".62" stop-color="#a67c48"/><stop offset="1" stop-color="#e6cc9c"/></linearGradient>' if METAL in art else ""
    head += f'<marker id="h" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0L10 5L0 10z" fill="{accent}"/></marker>'
    (OUT / f"{name}.svg").write_text(
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" role="img" aria-label="{label}"><style>{CSS}</style><defs>{head}{extra}{glyphs}</defs>{art}</svg>\n',
        "utf-8", newline="\n",
    )
    GLYPHS.clear()


def tag(x, y, label, c, fill, anchor="start", dot=False):
    w = bold.width(label, 19) + (54 if dot else 36)
    x = x - w if anchor == "end" else x
    s = rect(x, y, w, 40, fill, 20, stroke=c, sw=1.3, attrs='stroke-opacity=".6"')
    if dot:
        s += f'<circle class="b" cx="{x + 23}" cy="{y + 20}" r="5" fill="{c}"/>'
    return s + bold(label, x + (36 if dot else 18), y + 27, 19, c)


# What moves in each card, drawn in a 500 x 300 box.
def v_linguaforge(c, hi):
    s = rect(0, 0, 500, 74, "#2b120b", 14, stroke=c, attrs='stroke-opacity=".55"')
    s += body("Question", 20, 45, 19, hi) + naskh("كم رسوم العضوية السنوية للكبار؟", 480, 47, 28, INK, "end")
    s += rect(0, 96, 500, 204, "#210d08", 14, stroke="#5a2616")
    s += body("library-ar.pdf, page 3", 20, 126, 18, DIM)
    rnd = random.Random(3)
    for i in range(6):
        y = 146 + i * 25
        if i in (2, 3):
            continue
        w = rnd.randint(270, 440) if i < 2 else rnd.randint(150, 225)
        s += rect(480 - w, y, w, 9, c, 4, 0.25)
    lit = rect(16, 188, 468, 50, c, 8, 0.24) + rect(478, 188, 6, 50, c)
    lit += naskh("رسوم العضوية السنوية عشرة دنانير للكبار", 466, 221, 27, INK, "end")
    s += at(1.6, 8, lit) + naskh("رسوم العضوية السنوية عشرة دنانير للكبار", 466, 221, 27, INK, "end", attrs='opacity=".35"')
    s += f'<rect class="m" x="8" y="138" width="484" height="3" fill="{hi}" opacity=".8"><animate attributeName="y" values="138;292;138" dur="4s" repeatCount="indefinite"/></rect>'
    s += at(2.4, 8, rect(16, 252, 208, 36, c, 18) + bold("Quoted and verified", 120, 276, 18, "#1b0a06", "middle"))
    return s


def v_apex(c, hi):
    s = rect(150, 0, 200, 50, c, 10) + bold("CEO orchestrates", 250, 32, 20, "#120d2b", "middle")
    names = ["CFO", "CMO", "CRO", "CLO", "CHRO", "CTO"]
    for i, n in enumerate(names):
        x = i * 85
        d = f"M250 50V72H{x + 37}V94"
        s += wire(d, c, 1.8, head=False) + pulse(d, hi, 2.4, i * 0.4, 4)
        s += rect(x, 96, 75, 52, "#1a1640", 9, stroke=c, attrs='stroke-opacity=".6"')
        s += at(i * 0.9, 5.4, rect(x, 96, 75, 52, c, 9, 0.55), "s") + bold(n, x + 37.5, 129, 19, INK, "middle")
        s += wire(f"M{x + 37} 148V176", c, 1.8, head=False)
    s += rect(0, 178, 500, 8, hi, 4)
    for x, w, t, u in ((0, 156, "CDO", "precedent"), (172, 156, "QA", "verification"), (344, 156, "BRD", "escalation")):
        s += rect(x, 204, w, 44, "#1a1640", 9, stroke=c, attrs='stroke-opacity=".6"') + bold(t, x + 14, 232, 19, hi) + body(u, x + w - 10, 232, 16, SOFT, "end")
    s += wire("M250 250V266", c) + rect(120, 268, 260, 34, hi, 17) + bold("A person decides", 250, 291, 19, "#120d2b", "middle")
    return s


def v_darb(c, hi):
    s = body("Revenue, West", 0, 18, 18, DIM)
    vals = [96, 102, 98, 108, 112, 109, 115, 78, 60, 52]
    for i, v in enumerate(vals):
        x = i * 25
        s += rect(x, 150 - v, 17, v, INK if i == 7 else c, 3, 1 if i == 7 else (0.35 if i < 7 else 0.7), attrs='class="b"' if i == 7 else "")
    s += rect(0, 154, 242, 2, c, 0, 0.5)
    s += bold("Why did it fall?", 0, 192, 23, INK)
    steps = ["Plan the investigation", "Query, read-only", "Test each cause", "Verify every figure"]
    for i, t in enumerate(steps):
        y = i * 52
        s += rect(290, y, 210, 42, "#0c2a35", 9, stroke=c, attrs='stroke-opacity=".5"')
        s += at(i * 1.5, 6, rect(290, y, 210, 42, c, 9, 0.35)) + body(t, 304, y + 27, 18, INK)
        if i < 3:
            s += wire(f"M395 {y + 42}V{y + 51}", c, 2, head=False)
    s += wire("M184 156V170H262V21H286", c) + pulse("M184 156V170H262V21H286", INK, 3)
    s += rect(0, 216, 500, 84, "#071b23", 12, stroke=c, attrs='stroke-opacity=".5"')
    s += bold("Cause found", 18, 246, 19, c) + body("Stock of one product ran out. The query and its", 18, 270, 18, INK) + body("result are attached to the answer.", 18, 290, 18, INK)
    return s


def v_shifaa(c, hi):
    def bubble(y, t, mine, d):
        w = naskh.width(t, 23) + 32
        x = 252 - w if mine else 16
        art = rect(x, y, w, 48, c if mine else "#12382f", 16) + naskh(t, x + w - 16, y + 32, 23, "#04211b" if mine else INK, "end")
        return at(d, 9, art)

    s = rect(0, 0, 268, 300, "#0a231d", 18, stroke="#1c5145")
    s += body("WhatsApp", 20, 32, 18, DIM)
    s += bubble(50, "بدي موعد بكرا الصبح", True, 0)
    s += bubble(112, "في موعد الساعة عشرة", False, 1.6)
    s += bubble(174, "تمام، احجز", True, 3.2)
    s += bubble(236, "تم تأكيد الموعد", False, 4.8)
    rnd = random.Random(5)
    s += body("The doctor's calendar", 300, 20, 18, DIM)
    for r in range(5):
        for k in range(4):
            x, y = 300 + k * 51, 36 + r * 42
            if (r, k) == (2, 1):
                s += rect(x, y, 44, 35, "none", 5, stroke=c, sw=2.5) + at(4.6, 9, rect(x, y, 44, 35, INK, 5) + f'<path d="M{x + 12} {y + 18}l8 8 13-16" fill="none" stroke="#04211b" stroke-width="4.5"/>')
            else:
                s += rect(x, y, 44, 35, c, 5, rnd.choice([0.16, 0.24, 0.34]))
    s += rect(300, 256, 200, 44, "#0f3a30", 10, stroke=c) + bold("Code checks the slot", 400, 284, 18, hi, "middle")
    return s


def v_enterprise(c, hi):
    s = ""
    for i, t in enumerate(("Sales agent", "Supply agent", "Finance agent", "Executive agent")):
        y = i * 46
        s += rect(0, y, 150, 36, "#1d2a18", 8, stroke=c, attrs='stroke-opacity=".55"') + body(t, 12, y + 24, 17.5, INK)
        d = f"M150 {y + 18}H172V88H196"
        s += wire(d, c, 1.8, head=False) + pulse(d, hi, 2.8, i * 0.6, 4)
    s += rect(196, 34, 128, 110, c, 12) + bold("One API", 260, 78, 22, "#1c1405", "middle") + body("permissions", 260, 101, 17, "#1c1405", "middle") + body("and audit", 260, 121, 17, "#1c1405", "middle")
    for i, t in enumerate(("Sales, stock", "Purchasing", "Finance", "People, tasks")):
        y = i * 46
        s += rect(362, y, 138, 36, "#13291f", 8, stroke="#3f8a68") + body(t, 374, y + 24, 17.5, INK)
        s += wire(f"M324 88H343V{y + 18}H358", "#5fc79a", 1.8, head=False)
    s += body("Double-entry ledger, balanced by the database", 0, 214, 18, DIM)
    s += rect(0, 228, 500, 72, "#0f1f15", 12, stroke="#3f8a68")
    for side, x in (("Debit", 20), ("Credit", 268)):
        s += bold(side, x, 256, 18, c)
        for k, w in enumerate((96, 64)):
            s += rect(x + k * 108, 270, w if side == "Debit" else (64, 96)[k], 12, "#5fc79a", 5, 0.8, attrs='class="b"')
    return s + bold("=", 246, 272, 30, INK, "middle")


def v_talentflow(c, hi):
    s, rnd = "", random.Random(21)
    for k in range(4):
        s += f'<circle cx="{170 + k * 92}" cy="16" r="13" fill="{c}" opacity=".75"/>'
    for r, t in enumerate(("Python, 3 years", "Led a team", "SQL", "Arabic, English")):
        y = 42 + r * 50
        s += body(t, 0, y + 27, 17.5, SOFT)
        for k in range(4):
            x = 128 + k * 94
            s += rect(x, y, 86, 42, c, 7, 0.13)
            if (r, k) in {(1, 0), (2, 3), (3, 1)}:
                continue
            a, b = rnd.randint(42, 68), rnd.randint(26, 60)
            s += at((r + k) * 0.55, 9, rect(x + 9, y + 11, a, 7, hi, 3) + rect(x + 9, y + 25, b, 7, c, 3, 0.8))
    s += rect(0, 252, 500, 48, "#3a1a24", 12, stroke=c) + bold("Quoted evidence, never a score. People decide.", 250, 283, 19.5, INK, "middle")
    return s


def v_assistant(c, hi):
    s = rect(0, 0, 230, 300, "#1b2230", 12, stroke="#44546e")
    rnd = random.Random(8)
    for i in range(12):
        s += rect(20, 24 + i * 22, rnd.randint(110, 190), 8, c, 4, 0.28)
    s += at(1, 7, rect(12, 148, 206, 30, c, 6, 0.9))
    s += wire("M232 163H284", c) + pulse("M232 163H284", INK, 1.6, 1)
    s += rect(290, 100, 210, 126, "#232c3d", 12, stroke=c) + bold("Answer", 308, 134, 20, INK)
    s += "".join(rect(308, 150 + k * 18, w, 8, SOFT, 4, 0.6) for k, w in enumerate((168, 130))) + rect(308, 190, 104, 26, c, 13) + bold("Source 1", 360, 209, 16, "#141a26", "middle")
    return s + body("Not in the files?", 290, 262, 18, SOFT) + body("It says so.", 290, 286, 18, SOFT)


def v_bellabeat(c, hi):
    d = json.loads((ROOT / "tools/bellabeat.json").read_text())  # steps and calories, one pair per day
    X, Y = lambda v: 40 + 455 * v / 24000, lambda v: 262 - 250 * v / 5000
    s = "".join(rect(40, Y(v), 455, 1, c, 0, 0.25) + body(f"{v:,}", 34, Y(v) + 5, 13.5, DIM, "end") for v in (0, 2000, 4000))
    s += "".join(body(f"{v:,}", X(v), 281, 13.5, DIM, "middle") for v in (0, 10000, 20000))
    s += f'<g fill="{c}" opacity=".6">' + "".join(f'<circle cx="{X(a):.0f}" cy="{Y(b):.0f}" r="3"/>' for a, b in d["days"] if a <= 24000) + "</g>"
    p = f"M{X(0):.0f} {Y(d['at0']):.0f}L{X(24000):.0f} {Y(d['at0'] + 24000 * d['slope']):.0f}"
    s += f'<path d="{p}" stroke="{INK}" stroke-width="4"/>' + pulse(p, INK, 5, 0, 7)
    return s + body("Calories burned by daily steps, one dot per day", 495, 300, 16, SOFT, "end")


CARDS = {
    "linguaforge": dict(c="#ff5a2a", hi="#ffb08f", bg="#190a06", kind="Arabic AI platform", state="v1.0, private code", name="LINGUAFORGE X",
        sub="Arabic AI, from dataset to cited answer", text="A complete local platform: it trains Arabic models, compares and governs them, and answers questions about documents with a verified quote.",
        nums=[("331", "automated tests"), ("50", "model versions"), ("5", "Arabic NLP tools")],
        flow=["Version data", "Train models", "Compare, govern", "Read documents", "Quote evidence"],
        stack="Python, PyTorch, Transformers, FastAPI, PostgreSQL, ONNX Runtime, Next.js, Docker", art=v_linguaforge),
    "apex": dict(c="#a78bfa", hi="#ddd6fe", bg="#0e0b24", kind="Multi-agent decision intelligence", state="Completed team project, private code", name="APEX",
        sub="Autonomous Process & Enterprise X-Framework", text="A council of ten specialized AI units studies one decision from every side, verifies the claims, and hands a person a traceable result.",
        nums=[("10", "executive units"), ("4,327", "backend tests"), ("20/20", "requirements met")],
        flow=["Decision request", "Recall precedent", "Council debate", "Verify claims", "Human decision"],
        stack="LangGraph, FastAPI, PostgreSQL, pgvector, Next.js, provider-agnostic LLM routing", art=v_apex),
    "darb": dict(c="#22d3ee", hi="#cffafe", bg="#06161d", kind="AI data intelligence", state="Private code", name="DARB",
        sub="Autonomous business intelligence", text="Dashboards show what changed. DARB investigates why: it plans, queries the data, tests the causes and attaches the evidence.",
        nums=[("3", "alert detectors"), ("Read-only", "data access"), ("AR, EN", "answers")],
        flow=["Question", "Plan", "SQL and analysis", "Test causes", "Verified answer"],
        stack="Python, FastAPI, SQL, DuckDB, PostgreSQL, RAG, Claude, OpenAI, Next.js", art=v_darb),
    "shifaa": dict(c="#2dd4bf", hi="#ccfbf1", bg="#061a16", kind="Conversational AI product", state="Private code", name="SHIFAA",
        sub="AI assistant for clinics on WhatsApp", text="Patients book, ask and reschedule in Arabic or English. Every slot is checked against the real calendar before it is offered.",
        nums=[("942", "automated tests"), ("AR, EN", "conversations"), ("Live", "calendar checks")],
        flow=["Patient message", "Understand", "Check calendar", "Confirm", "Remind, refill"],
        stack="LangGraph, Claude, FastAPI, PostgreSQL, pgvector, WhatsApp Cloud API, Next.js", art=v_shifaa),
    "enterpriseflow": dict(c="#f4b942", hi="#fde9b8", bg="#0c150f", kind="Business operations platform", state="Portfolio MVP, private code", name="EnterpriseFlow AI",
        sub="Connected business operations", text="Sales, stock, purchasing and finance in one Arabic-first workspace. AI agents propose, people approve, one API enforces the rules.",
        nums=[("4", "governed agents"), ("5", "n8n workflows"), ("1", "audited API for all")],
        flow=["Lead", "Quote", "Approval", "Order, stock", "Invoice, ledger"],
        stack="Next.js, TypeScript, FastAPI, Python, PostgreSQL, n8n, Docker", art=v_enterprise),
    "talentflow": dict(c="#fb7185", hi="#ffe4e6", bg="#1b0c12", kind="HR automation platform", state="Portfolio release, private code", name="TalentFlow AI",
        sub="People. Intelligence. Growth.", text="Hiring and the whole employee lifecycle on one platform, with quoted evidence for every candidate and a person behind every decision.",
        nums=[("20", "n8n workflows"), ("22", "application pages"), ("AR, EN", "interface")],
        flow=["Requisition", "CV evidence", "Interview", "Approved offer", "Onboarding"],
        stack="Python, FastAPI, PostgreSQL, n8n, Next.js, TypeScript, Docker", art=v_talentflow),
    "assistant": dict(c="#c3cede", hi="#eef2f8", bg="#10151f", kind="Grounded RAG", state="Public repository", name="Knowledge Assistant",
        sub="Built during my AI internship", text="Ask your own files a question. It answers only from what they say, lists its sources, and says when the answer is not there.",
        nums=[("5", "file formats"), ("Cited", "every answer"), ("Local", "vector index")],
        flow=["Add files", "Chunk, embed", "Retrieve", "Answer", "Cite sources"],
        stack="Python, Google Gemini, custom vector store, pypdf, pytest", art=v_assistant),
    "bellabeat": dict(c="#60a5fa", hi="#dbeafe", bg="#081226", kind="Data analytics", state="Public repository", name="Bellabeat",
        sub="Fitness data analysis", text="From raw Fitbit records to marketing recommendations: cleaning, joining, feature engineering, behaviour analysis and a dashboard.",
        nums=[("33", "participants"), ("396", "active days"), ("2", "datasets joined")],
        flow=["Raw data", "Clean, join", "Explore", "Find patterns", "Recommend"],
        stack="Python, Pandas, NumPy, Matplotlib, Seaborn, Tableau, Excel", art=v_bellabeat),
}


def ground(w, h, c, bg, r=22):
    extra = f'<radialGradient id="g" cx="88%" cy="0%" r="80%"><stop stop-color="{c}" stop-opacity=".26"/><stop offset="1" stop-color="{c}" stop-opacity="0"/></radialGradient><linearGradient id="l"><stop stop-color="{c}"/><stop offset="1" stop-color="{c}" stop-opacity=".15"/></linearGradient><clipPath id="k"><rect width="{w}" height="{h}" rx="{r}"/></clipPath>'
    return extra, f'<rect width="{w}" height="{h}" fill="{bg}"/><rect width="{w}" height="{h}" fill="url(#g)"/>'


def card(key, d):
    c, hi, W, H = d["c"], d["hi"], 1200, 650
    extra, s = ground(W, H, c, d["bg"])
    s += rect(0, 0, W, 5, "url(#l)")
    s += tag(44, 38, d["kind"], c, d["bg"]) + tag(W - 44, 38, d["state"], SOFT, d["bg"], "end", True)
    size = min(78, 560 / black.width(d["name"], 1))
    s += black(d["name"], 42, 168, size, INK, track=-1) + bold(d["sub"], 44, 208, 25, hi)
    for i, row in enumerate(body.lines(d["text"], 540, 22)):
        s += body(row, 44, 250 + i * 31, 22, SOFT)
    x = 44
    for n, t in d["nums"]:
        s += black(n, x, 402, 40, c) + body(t, x, 430, 18.5, SOFT)
        x += max(black.width(n, 40), body.width(t, 18.5)) + 38
    if x - 38 > 630:
        print("numbers too wide", key, x - 38)
    s += f'<g transform="translate(656 112)">{d["art"](c, hi)}</g>'
    n, gap = len(d["flow"]), 30
    w = (W - 88 - gap * (n - 1)) / n
    for i, t in enumerate(d["flow"]):
        X = 44 + i * (w + gap)
        last = i == n - 1
        s += rect(X, 474, w, 62, c if last else d["bg"], 12, stroke=c, attrs="" if last else 'stroke-opacity=".5"')
        if not last:
            s += at(i * 1.2, 6, rect(X, 474, w, 62, c, 12, 0.22)) + wire(f"M{X + w + 3} 505H{X + w + gap - 4}", c, 2.4)
        s += bold(t, X + w / 2, 512, 20.5, d["bg"] if last else INK, "middle")
    s += rect(44, 572, W - 88, 1.5, c, 0, 0.3) + bold("Stack", 44, 611, 19, c) + body(d["stack"], 108, 611, 20, SOFT)
    if 108 + body.width(d["stack"], 20) > W - 44:
        print("stack too wide", key)
    label = f"{d['name']}, {d['sub']}. {d['text']} Steps: {', '.join(d['flow'])}. Stack: {d['stack']}.".replace("&", "&amp;")
    save(key, W, H, f'<g clip-path="url(#k)">{s}</g>', label, c, extra)


def card_phone(key, d):
    c, hi, W = d["c"], d["hi"], 640
    s = tag(36, 34, d["kind"], c, d["bg"])
    size = min(76, 568 / black.width(d["name"], 1))
    s += black(d["name"], 34, 158, size, INK, track=-1) + bold(d["sub"], 36, 200, min(27, 568 / bold.width(d["sub"], 1)), hi)
    y = 246
    for row in body.lines(d["text"], 568, 26):
        s += body(row, 36, y, 26, SOFT)
        y += 36
    x, y = 36, y + 38
    for n, t in d["nums"]:
        s += black(n, x, y, 40, c) + body(t, x, y + 30, 21, SOFT)
        x += max(black.width(n, 40), body.width(t, 21)) + 30
    if x - 30 > 620:
        print("numbers too wide for a phone", key, x - 30)
    y += 70
    s += f'<g transform="translate(36 {y:.0f}) scale(1.136)">{d["art"](c, hi)}</g>'
    y += 372
    s += rect(36, y, 568, 1.5, c, 0, 0.3)
    y += 38
    for row in body.lines(d["stack"], 568, 23):
        s += body(row, 36, y, 23, SOFT)
        y += 32
    H = round(y + 4)
    extra, back = ground(W, H, c, d["bg"])
    save(f"{key}-m", W, H, f'<g clip-path="url(#k)">{back}{rect(0, 0, W, 5, "url(#l)")}{s}</g>', f"{d['name']}, {d['sub']}. {d['text']}".replace("&", "&amp;"), c, extra)


def tile(key, d, area):
    c, W, H = d["c"], 590, 132
    extra, s = ground(W, H, c, d["bg"], 16)
    s += rect(0, 0, 8, H, c) + black(d["name"], 34, 60, min(33, 400 / black.width(d["name"], 1)), INK) + body(area, 34, 96, 22, SOFT)
    s += f'<circle cx="528" cy="66" r="25" fill="none" stroke="{c}" stroke-width="2.5" class="f"/><path d="M528 55v20m-9-9 9 9 9-9" fill="none" stroke="{c}" stroke-width="3.5" class="b"/>'
    save(f"go-{key}", W, H, f'<g clip-path="url(#k)">{s}</g>', f"Go to {d['name']}: {area}", c, extra)
    W, H = 320, 170
    extra, s = ground(W, H, c, d["bg"], 16)
    s += rect(0, 0, W, 7, c) + black(d["name"], 22, 66, min(34, 276 / black.width(d["name"], 1)), INK)
    for i, row in enumerate(body.lines(area, 280, 24)):
        s += body(row, 22, 104 + i * 31, 24, SOFT)
    save(f"go-{key}-m", W, H, f'<g clip-path="url(#k)">{s}</g>', f"Go to {d['name']}: {area}", c, extra)


def orbit(cx, cy, R, size):
    """The project map: every system feeds one idea."""
    s = ""
    for r, t, o in ((R * 0.47, 40, 0.9), (R, 90, 0.5), (R * 1.28, 140, 0.25)):
        s += f'<circle class="x" cx="{cx}" cy="{cy}" r="{r:.0f}" fill="none" stroke="{GOLD}" stroke-width="1.6" stroke-opacity="{o}" stroke-dasharray="3 11"><animateTransform attributeName="transform" type="rotate" from="0 {cx} {cy}" to="{-360 if r == R else 360} {cx} {cy}" dur="{t}s" repeatCount="indefinite"/></circle>'
    names = ["linguaforge", "darb", "enterpriseflow", "assistant", "bellabeat", "talentflow", "shifaa", "apex"]
    for i, k in enumerate(names):
        d, a = CARDS[k], math.radians(-90 + i * 45)
        x, y, side = cx + R * math.cos(a), cy + R * math.sin(a), math.cos(a)
        p = f"M{x:.0f} {y:.0f}L{cx} {cy}"
        s += f'<path d="{p}" stroke="{d["c"]}" stroke-width="1.6" stroke-opacity=".5"/>' + pulse(p, d["c"], 3.2, i * 0.4, 5)
        s += f'<circle cx="{x:.0f}" cy="{y:.0f}" r="17" fill="#0a0908" stroke="{d["c"]}" stroke-width="3"/><circle class="b" style="animation-delay:-{i * .4:.1f}s" cx="{x:.0f}" cy="{y:.0f}" r="8" fill="{d["c"]}"/>'
        label = {"assistant": "Assistant"}.get(k, d["name"].replace(" AI", ""))
        if 0.1 < abs(side) < 0.9:
            s += bold(label, x + (28 if side > 0 else -28), y + 7, size, INK, "start" if side > 0 else "end")
        else:
            s += bold(label, x, y + (-30 if i == 0 else 28 + size), size, INK, "middle")
    core = R * 0.35
    s += f'<circle cx="{cx}" cy="{cy}" r="{core:.0f}" fill="{METAL}"/><circle class="m" cx="{cx}" cy="{cy}" r="{core:.0f}" fill="none" stroke="{GOLD}" stroke-width="3"><animate attributeName="r" values="{core:.0f};{core * 1.7:.0f}" dur="3s" repeatCount="indefinite"/><animate attributeName="opacity" values=".9;0" dur="3s" repeatCount="indefinite"/></circle>'
    return s + bold("Evidence", cx, cy + 1, 23, "#0a0908", "middle") + body("first", cx, cy + 25, 20, "#0a0908", "middle")


def intro(x, y, width, name, sub, size):
    s = tag(x, y, "AI engineering portfolio", PALE, "#15120e", dot=True)
    y += 60 + name
    s += black("Rami", x - 3, y, name, INK, track=-2) + black("Abu Lebdeh", x - 3, y + name * 0.98, name, INK, track=-2)
    y += name * 0.98 + sub * 2
    s += bold("Data Science and Artificial Intelligence", x, y, sub, PALE)
    y += sub * 2.4
    s += body("I build", x, y, size - 4, SOFT)
    for i, t in enumerate(("Agentic AI and multi-agent systems", "Arabic NLP and language models", "Retrieval with verified answers", "Data and decision intelligence")):
        s += f'<g class="{"p0" if i == 0 else "p"}" style="animation-delay:{i * 3}s">{bold(t, x, y + size * 1.35, size, INK)}</g>'
    y += size * 1.35 + 24
    return s + rect(x, y, width, 3, "#3a3022", 1) + f'<rect class="m" x="{x}" y="{y:.0f}" width="{width}" height="3" fill="{GOLD}"><animate attributeName="width" values="0;{width}" dur="3s" repeatCount="indefinite"/></rect>'


def hero():
    global CSS
    keep = CSS
    CSS += ".p,.p0{animation:p 12s linear infinite}.p{opacity:0}@keyframes p{0%{opacity:0}2%,23%{opacity:1}25%,100%{opacity:0}}@media(prefers-reduced-motion:reduce){.p,.p0{animation:none}}"
    label = "Rami Abu Lebdeh. Data Science and Artificial Intelligence, Amman, Jordan. I build agentic AI and multi-agent systems, Arabic NLP and language models, retrieval with verified answers, and data and decision intelligence. A map shows eight projects around one idea: evidence first."
    glow = lambda e, x, y: e.replace('cx="88%" cy="0%" r="80%"', f'cx="{x}%" cy="{y}%" r="58%"').replace(".26", ".3")
    W, H = 1200, 600
    extra, s = ground(W, H, GOLD, "#0a0908", 26)
    s += orbit(900, 300, 190, 20) + intro(52, 54, 470, 84, 25, 27)
    s += body("Amman, Jordan", 52, 552, 20, DIM) + body("B.Sc. expected 2027", 522, 552, 20, DIM, "end")
    save("hero", W, H, f'<g clip-path="url(#k)">{s}</g>', label, GOLD, glow(extra, 76, 50))
    W, H = 640, 1060
    extra, s = ground(W, H, GOLD, "#0a0908", 26)
    s += intro(40, 44, 560, 84, 28, 32) + orbit(320, 760, 190, 23)
    save("hero-m", W, H, f'<g clip-path="url(#k)">{s}</g>', label, GOLD, glow(extra, 50, 72))
    CSS = keep


def section(key, title, sub, strength=0):
    W, H = 1200, 108
    extra, s = ground(W, H, GOLD, "#0a0908", 18)
    s += black(title, 40, 55, 38, INK, track=-0.5) + body(sub, 40, 86, 21, SOFT)
    if strength:
        for i in range(3):
            s += rect(1080 + i * 28, 70 - i * 18, 18, 14 + i * 18, METAL if i < strength else "#3a3022", 4, attrs=f'class="b" style="animation-delay:{i * .3}s"' if i < strength else "")
    else:
        s += wire("M880 54H1150", GOLD, 2.4) + pulse("M880 54H1150", PALE, 3)
    save(f"s-{key}", W, H, f'<g clip-path="url(#k)">{s}</g>', f"{title}. {sub}", GOLD, extra)
    rows = body.lines(sub, 560, 25)
    W, H = 640, 106 + 34 * len(rows)
    extra, s = ground(W, H, GOLD, "#0a0908", 18)
    s += black(title, 36, 64, min(42, 568 / black.width(title, 1)), INK) + "".join(body(t, 36, 106 + i * 34, 25, SOFT) for i, t in enumerate(rows))
    save(f"s-{key}-m", W, H, f'<g clip-path="url(#k)">{s}</g>', f"{title}. {sub}", GOLD, extra)


def button(key, label, W=280, c=GOLD):
    H = 72
    s = rect(2, 2, W - 4, H - 4, "#0a0908", 16, stroke=METAL, sw=2.5) + rect(22, 25, 7, 22, c, 3, attrs='class="b"') + bold(label, 46, 45, 25, INK)
    save(f"b-{key}", W, H, s, label)


def journey():
    W, H = 1200, 250
    extra, s = ground(W, H, GOLD, "#0a0908")
    stops = [("bellabeat", "Analyse"), ("darb", "Investigate"), ("apex", "Decide"), ("shifaa", "Act"), ("enterpriseflow", "Operate"), ("talentflow", "People"), ("linguaforge", "Language")]
    line = "M96 122H1104"
    s += bold("From data, to decisions, to language", 600, 52, 25, PALE, "middle") + wire(line, SOFT, 2.4, head=False) + pulse(line, INK, 9, 0, 8)
    for i, (k, verb) in enumerate(stops):
        d, x = CARDS[k], 96 + i * 168
        s += f'<circle cx="{x}" cy="122" r="19" fill="#0a0908" stroke="{d["c"]}" stroke-width="3"/><circle class="b" style="animation-delay:{i * 1.3}s" cx="{x}" cy="122" r="9" fill="{d["c"]}"/>'
        s += bold(d["name"], x, 176, 18.5, INK, "middle") + body(verb, x, 204, 19, d["c"], "middle")
    save("journey", W, H, f'<g clip-path="url(#k)">{s}</g>', "From data to decisions to language: Bellabeat, DARB, APEX, SHIFAA, EnterpriseFlow AI, TalentFlow AI, LINGUAFORGE X.", GOLD, extra)
    W, H = 640, 100 + len(stops) * 78
    extra, s = ground(W, H, GOLD, "#0a0908")
    line = f"M66 110V{110 + 78 * (len(stops) - 1)}"
    s += bold("From data, to decisions, to language", 36, 56, 28, PALE) + wire(line, SOFT, 2.4, head=False) + pulse(line, INK, 9, 0, 8)
    for i, (k, verb) in enumerate(stops):
        d, y = CARDS[k], 110 + i * 78
        s += f'<circle cx="66" cy="{y}" r="19" fill="#0a0908" stroke="{d["c"]}" stroke-width="3"/><circle cx="66" cy="{y}" r="9" fill="{d["c"]}"/>' + bold(d["name"], 110, y + 10, 28, INK) + body(verb, 604, y + 9, 26, d["c"], "end")
    save("journey-m", W, H, f'<g clip-path="url(#k)">{s}</g>', "From data to decisions to language, in seven projects.", GOLD, extra)


def matrix():
    """Which tool was used where: the skills list, with its evidence."""
    cols = ["linguaforge", "apex", "darb", "shifaa", "enterpriseflow", "talentflow", "assistant", "bellabeat"]
    rows = [("Python", "11111111"), ("FastAPI", "11111100"), ("PostgreSQL", "11111100"), ("Next.js, TypeScript", "11111100"), ("RAG and retrieval", "11110110"), ("LangGraph", "01010000"),
            ("pgvector", "01010000"), ("n8n", "00001100"), ("Docker", "11011100"), ("PyTorch, Transformers", "10000000"), ("Pandas, NumPy", "00000001")]
    W, H = 1200, 120 + len(rows) * 46
    extra, s = ground(W, H, GOLD, "#0a0908")
    X = lambda i: 350 + i * 110
    for i, k in enumerate(cols):
        name = {"assistant": "Assistant", "enterpriseflow": "Enterprise", "talentflow": "TalentFlow", "linguaforge": "LINGUAFORGE"}.get(k, CARDS[k]["name"])
        s += bold(name, X(i), 66, 17, CARDS[k]["c"], "middle")
    for r, (name, used) in enumerate(rows):
        y = 116 + r * 46
        s += rect(40, y + 22, W - 80, 1, SOFT, 0, 0.13) + bold(name, 44, y + 7, 21, INK)
        for i, u in enumerate(used):
            if u == "1":
                s += f'<circle class="w" style="--t:9s;--d:{(i + r * .6) * .5:.1f}s" cx="{X(i)}" cy="{y}" r="11" fill="{CARDS[cols[i]]["c"]}" opacity=".9"/>'
            else:
                s += f'<circle cx="{X(i)}" cy="{y}" r="3.5" fill="{SOFT}" opacity=".25"/>'
    label = "Tools by project. " + ". ".join(f"{n}: {', '.join(CARDS[cols[i]]['name'] for i, u in enumerate(used) if u == '1')}" for n, used in rows)
    save("matrix", W, H, f'<g clip-path="url(#k)">{s}</g>', label, GOLD, extra)
    W, y, s = 640, 58, ""
    for name, used in rows:
        s += bold(name, 36, y, 28, INK)
        x, y = 36, y + 38
        for i, u in enumerate(used):
            if u == "1":
                t = {"assistant": "Assistant"}.get(cols[i], CARDS[cols[i]]["name"].replace(" AI", "").replace("LINGUAFORGE X", "LINGUAFORGE"))
                w = body.width(t, 23) + 42
                if x + w - 18 > 604:
                    x, y = 36, y + 34
                s += f'<circle cx="{x + 8:.0f}" cy="{y - 8}" r="8" fill="{CARDS[cols[i]]["c"]}"/>' + body(t, x + 24, y, 23, SOFT)
                x += w
        y += 54
    H = y - 14
    extra, back = ground(W, H, GOLD, "#0a0908")
    save("matrix-m", W, H, f'<g clip-path="url(#k)">{back}{s}</g>', label, GOLD, extra)


def footer():
    W, H = 1200, 150
    extra, s = ground(W, H, GOLD, "#0a0908")
    line = "M180 46H1020"
    s += wire(line, GOLD, 2, head=False) + pulse(line, PALE, 4, 0, 6) + black("Systems people can check, and rely on.", 600, 96, 31, INK, "middle") + body("Rami Abu Lebdeh, Amman, Jordan", 600, 126, 19, DIM, "middle")
    save("footer", W, H, f'<g clip-path="url(#k)">{s}</g>', "Systems people can check, and rely on. Rami Abu Lebdeh, Amman, Jordan", GOLD, extra)


if __name__ == "__main__":
    areas = dict(linguaforge="Arabic NLP, MLOps, document AI", apex="Multi-agent decision intelligence", darb="AI data investigation", shifaa="WhatsApp agent for clinics",
                 enterpriseflow="Sales, stock and finance platform", talentflow="Hiring and HR automation", assistant="RAG with cited sources", bellabeat="Data analysis and BI")
    for k, d in CARDS.items():
        card(k, d)
        card_phone(k, d)
        tile(k, d, areas[k])
    hero(), journey(), matrix(), footer()
    section("map", "Project map", "Eight systems. Pick one to jump to it.")
    section("flagship", "Flagship AI systems", "The deepest engineering: agents, language models, retrieval and verification", 3)
    section("platforms", "Business platforms", "Complete products where AI works inside real operations", 2)
    section("foundations", "Foundations", "Public repositories: retrieval and data analysis", 1)
    section("approach", "How I engineer", "Eight principles, each one visible in a project")
    section("tools", "Tools, and where I used them", "Every dot is a project that runs on it")
    section("background", "Experience and education", "Internship, degree and certifications")
    for k, t in (("projects", "Projects"), ("tools", "Tools"), ("background", "Experience"), ("contact", "Contact")):
        button(k, t)
    button("linkedin", "LinkedIn", 220), button("email", "rami.lebdeh2005@gmail.com", 430), button("github", "GitHub", 200)
