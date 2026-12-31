"""Convert the Fresh-notes md pages to HTML in the shared site shell. Wording is kept exactly."""
import re, os, html, shutil, runpy
from urllib.parse import unquote
BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))   # the Fresh-notes folder
ASSETS = f"{BASE}/assets"
# a subject is any folder holding a subject.py, with its notes in md/ and its pages written to html/
SUBJECTS = sorted(((d, runpy.run_path(f"{BASE}/{d}/subject.py")) for d in os.listdir(BASE) if os.path.isfile(f"{BASE}/{d}/subject.py")),
                  key=lambda x: (x[1]["ORDER"], x[0]))
E = lambda s: html.escape(s, quote=False)

def href_path(p):
    """Link to a page in another section: ../Folder%20Name/File -> ../folder-name/File"""
    if p.startswith("../../"):   # a page in another subject
        return p
    if p.startswith("../"):
        import html as _h
        _, folder, fn = p.split("/", 2)
        name = _h.unescape(unquote(folder))
        for _l, _md, _sec, _pg in SECTIONS:
            if _md == name:
                return "../" + _sec + "/" + fn
        return "../" + name.lower().replace(" ", "-") + "/" + fn
    return p

def inline(s):
    s = E(s).replace("&lt;br&gt;", "<br>")
    s = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", s)
    s = re.sub(r"(?<![*\w])\*([^*\s][^*]*?)\*(?![*\w])", r"<em>\1</em>", s)   # *italic*
    s = re.sub(r"`([^`]+)`", r"<code>\1</code>", s)
    s = re.sub(r"\[([^\]]+)\]\((#[^)]+)\)", lambda m: f'<a href="{m.group(2)}">{m.group(1)}</a>', s)
    s = re.sub(r"\[([^\]]+)\]\(([^)#]+)\.md(#[^)]*)?\)", lambda m: f'<a href="{href_path(m.group(2))}.html{m.group(3) or ""}">{m.group(1)}</a>', s)
    s = re.sub(r"\[([^\]]+)\]\((https?://[^)\s]+)\)", lambda m: f'<a href="{m.group(2)}" target="_blank" rel="noopener">{m.group(1)}</a>', s)
    return s

CSS_PAGER = '\n/* previous / index / next: fixed three-column layout, long titles wrap onto two lines */\n.page-nav { display: grid; grid-template-columns: 1fr auto 1fr; align-items: stretch; }\n.page-nav .btn { white-space: normal; text-align: center; line-height: 1.3; justify-content: center; }\n.page-nav .pager-prev { grid-column: 1; justify-self: start; }\n.page-nav .pager-index { grid-column: 2; }\n.page-nav .pager-next { grid-column: 3; justify-self: end; }\n@media (max-width: 560px) {\n  .page-nav { grid-template-columns: 1fr 1fr; }\n  .page-nav .pager-prev { grid-column: 1; grid-row: 1; }\n  .page-nav .pager-next { grid-column: 2; grid-row: 1; }\n  .page-nav .pager-index { grid-column: 1 / -1; grid-row: 2; justify-self: center; }\n}\n'

CSS_COLLAPSE = '\n/* collapsible sidebar groups and index sections */\n.sb-toggle { display: flex; align-items: center; justify-content: space-between; width: calc(100% - 8px); background: none; border: 0; padding: 0; cursor: pointer; text-align: left; font-family: inherit; }\n.sb-toggle:hover { color: var(--text); }\n.sb-toggle::after { content: "▸"; font-size: 12px; margin-right: 4px; transition: transform .15s; }\n.sb-toggle[aria-expanded="true"]::after { transform: rotate(90deg); }\n.sb-group > ul[hidden] { display: none; }\ndetails.toc-group > summary { cursor: pointer; list-style: none; display: flex; align-items: center; justify-content: space-between; gap: 12px; }\ndetails.toc-group > summary::-webkit-details-marker { display: none; }\ndetails.toc-group > summary h2 { margin: 0; }\ndetails.toc-group > summary::after { content: "▸"; color: var(--text-muted); transition: transform .15s; }\ndetails.toc-group[open] > summary::after { transform: rotate(90deg); }\ndetails.toc-group[open] > summary { margin-bottom: 8px; }\n\n/* index as a book contents list: chapter, then its pages indented below */\ndetails.toc-group { background: none; border: 0; border-radius: 0; box-shadow: none; padding: 0; margin: 0 0 8px; }\ndetails.toc-group > summary { padding: 10px 0 8px; border-bottom: 1px solid var(--border); }\ndetails.toc-group > summary h2 { font-size: 1.15rem; }\ndetails.toc-group[open] > summary { margin-bottom: 4px; }\ndetails.toc-group .toc-list { margin-left: 28px; }\ndetails.toc-group .toc-list li { border-top: 0; padding: 5px 0; }\n@media (max-width: 600px) { details.toc-group { padding: 0; } details.toc-group .toc-list { margin-left: 18px; } }\n\n/* index polish: numbered chapters, serif titles, pages hang off a teal rule */\nmain.page { counter-reset: chap; }\ndetails.toc-group { margin: 0 0 14px; }\ndetails.toc-group > summary { padding: 12px 4px 10px; border-bottom: 1px solid var(--border); border-radius: 8px 8px 0 0; transition: background .15s; }\ndetails.toc-group > summary:hover { background: var(--surface-2); }\ndetails.toc-group > summary h2 { display: flex; align-items: baseline; gap: 14px; font-family: var(--font-serif); font-size: 1.3rem; font-weight: 600; }\ndetails.toc-group > summary h2::before { counter-increment: chap; content: counter(chap, decimal-leading-zero); font-family: var(--font-sans); font-size: .8rem; font-weight: 700; letter-spacing: .06em; color: var(--accent-text); background: var(--accent-soft); padding: 3px 9px; border-radius: 999px; }\ndetails.toc-group .toc-list { margin: 8px 0 4px 16px; padding-left: 22px; border-left: 2px solid var(--accent-soft); }\ndetails.toc-group .toc-list li { padding: 0; }\ndetails.toc-group .toc-list li a { display: block; padding: 6px 10px; margin-left: -10px; border-radius: 8px; color: var(--text); text-decoration: none; transition: background .15s, color .15s; }\ndetails.toc-group .toc-list li a:hover { background: var(--accent-soft); color: var(--accent-text); text-decoration: none; }\n@media (max-width: 600px) { details.toc-group .toc-list { margin-left: 8px; padding-left: 14px; } }\n\n/* wider reading column, centred in the space beside the sidebar (and on the page when the sidebar is hidden), so it never switches alignment */\n.layout > .page { max-width: 900px; margin: 0 auto; padding-left: 40px; padding-right: 40px; }\n@media (max-width: 999px) { .layout > .page { padding-left: 24px; padding-right: 24px; } }\n@media (max-width: 600px) { .layout > .page { padding-left: 16px; padding-right: 16px; } }\n'

PENDING = [  # chapters of the course still to be written up (no pages yet), in course order; the index shows a "Still to write" section only while this has entries
]
CSS_PENDING = """
/* chapters still to be written */
.pending { margin-top: 28px; }
.pending h2 { font-family: var(--font-serif); font-size: 1.3rem; margin: 0 0 4px; padding: 10px 4px; border-bottom: 1px solid var(--border); }
.pending p { color: var(--text-muted); margin: 8px 4px 6px; }
.pending ul { list-style: none; margin: 0; padding: 0; }
.pending li { display: flex; align-items: center; justify-content: space-between; gap: 12px; padding: 8px 4px; border-bottom: 1px dashed var(--border); color: var(--text-muted); }
.pending li::after { content: "pending"; font-size: .75rem; font-weight: 700; letter-spacing: .04em; text-transform: uppercase; padding: 2px 10px; border-radius: 999px; border: 1px solid var(--border); white-space: nowrap; }
"""
CSS_CHAPTER = '\n/* collapsible chapters on a page (All Amazon Services) */\ndetails.chapter { border-bottom: 1px solid var(--border); }\ndetails.chapter > summary { cursor: pointer; list-style: none; display: flex; align-items: center; justify-content: space-between; gap: 12px; padding: 4px 4px; border-radius: 8px; transition: background .15s; }\ndetails.chapter > summary::-webkit-details-marker { display: none; }\ndetails.chapter > summary:hover { background: var(--surface-2); }\ndetails.chapter > summary h2 { margin: 14px 0 10px; }\ndetails.chapter > summary::after { content: "▸"; color: var(--text-muted); transition: transform .15s; }\ndetails.chapter[open] > summary::after { transform: rotate(90deg); }\ndetails.chapter > :last-child { margin-bottom: 18px; }\n.chapter-tools { display: flex; gap: 10px; margin: 0 0 6px; }\n.chapter-tools .btn { padding: 6px 14px; font-size: .9rem; font-family: inherit; cursor: pointer; }\n.service-table td:first-child { width: 260px; padding-right: 28px; }\n.service-table a { text-decoration: none; }\n.service-table a:hover { text-decoration: underline; }\n.service-table td { vertical-align: top; }\n'

COLLAPSIBLE = {'All-Amazon-Services'}

# Tags column (All Amazon Services): "Region, Serverless" -> coloured pills; extra words in brackets stay on the pill
TAG_KIND = {"global": "global", "region": "region", "az": "az", "serverless": "serverless", "managed": "managed", "self-managed": "self",
            "concept": "concept", "feature": "feature", "pricing": "pricing", "tool": "tool", "program": "program"}
def tags_html(cell):
    pills = []
    for item in [x.strip() for x in re.split(r",(?![^(]*\))", cell) if x.strip()]:
        first = item.split(" ")[0].lower()
        pills.append(f'<span class="tag tag-{TAG_KIND.get(first, "other")}">{inline(item)}</span>')
    return " ".join(pills)
LEGEND_ROWS = [  # (group heading, [(kind, tag, meaning)])
    ("Where it lives", [("global", "Global", "not tied to a Region"), ("region", "Region", "in one Region (can span its AZs)"),
                        ("az", "AZ", "always in a single AZ")]),
    ("Who runs it", [("self", "Self-managed", "you run the OS"), ("managed", "Managed", "AWS runs it, but you pick capacity or pay while it runs"),
                     ("serverless", "Serverless", "no capacity to pick, pay per use")]),
    ("Not a service", [("concept", "Concept", "an idea, model or strategy"), ("feature", "Feature", "part of a bigger service"),
                       ("pricing", "Pricing", "a way to buy or pay"), ("tool", "Tool", "helps you build, plan or check"),
                       ("program", "Program", "an AWS program, team or community")]),
]
TAG_LEGEND = (
    '<details class="tag-panel"><summary><span class="tag-panel-title">Tags and filters</span>'
    '<span class="tag-panel-active" data-tag-summary hidden></span>'
    '<button type="button" class="btn secondary" data-tag-clear hidden>Show all</button></summary>'
    '<div class="tag-legend">'
    + "".join('<div class="legend-group"><div class="legend-title">' + h + '</div>'
              + "".join(f'<div class="legend-row"><button type="button" class="tag tag-{k}" data-tag-filter="{k}" aria-pressed="false">{t}</button>'
                        f'<span class="legend-text">: {m}</span></div>' for k, t, m in rows) + '</div>' for h, rows in LEGEND_ROWS)
    + '<div class="legend-foot"><span class="legend-hint" data-tag-status>Click a tag to show only those rows. Pick one from each group to combine them.</span>'
      '<button type="button" class="btn secondary" data-tag-clear hidden>Show all</button></div>'
    '</div></details>\n')
CSS_TAGS = """
/* tag pills in the All Amazon Services table */
.tag { --t: #64748b; --t-on: #fff; display: inline-block; margin: 2px 4px 2px 0; padding: 1px 9px; border-radius: 999px; font-size: .78rem; font-weight: 650;
  line-height: 1.6; white-space: nowrap; color: var(--t); background: color-mix(in srgb, var(--t) 13%, transparent);
  border: 1px solid color-mix(in srgb, var(--t) 30%, transparent); font-family: inherit; }
.tag-global { --t: #7c3aed; } .tag-region { --t: #2563eb; } .tag-az { --t: #0d9488; }
.tag-serverless { --t: #16a34a; } .tag-managed { --t: #d97706; } .tag-self { --t: #e11d48; }
.tag-concept, .tag-feature, .tag-pricing, .tag-tool, .tag-program { --t: #64748b; }
.service-table td.tags { width: 200px; white-space: normal; }

/* legend: one line per tag, the tags work as filters */
.tag-legend { display: grid; grid-template-columns: repeat(auto-fit, minmax(250px, 1fr)); gap: 10px 28px; margin: 0 0 14px; padding: 14px 18px;
  background: var(--surface); border: 1px solid var(--border); border-radius: 12px; font-size: .9rem; }
.legend-title { font-size: .72rem; font-weight: 800; letter-spacing: .1em; text-transform: uppercase; color: var(--text-muted); margin-bottom: 4px; }
.legend-row { display: flex; align-items: baseline; margin: 3px 0; }
.legend-row .tag { min-width: 104px; text-align: center; margin: 0; cursor: pointer; transition: background .15s, color .15s, opacity .15s; }
.legend-row .tag:hover { background: color-mix(in srgb, var(--t) 24%, transparent); }
.legend-row .tag[aria-pressed="true"] { background: var(--t); color: var(--t-on); border-color: var(--t); }
.legend-group.has-active .tag[aria-pressed="false"] { opacity: .5; }
.legend-text { color: var(--text-muted); margin-left: 2px; }
.legend-foot { grid-column: 1 / -1; display: flex; align-items: center; justify-content: space-between; gap: 12px; flex-wrap: wrap;
  padding-top: 8px; border-top: 1px dashed var(--border); }
.legend-hint { color: var(--text-muted); font-size: .85rem; }
.legend-hint strong { background: none; padding: 0; color: var(--text); }
.legend-foot .btn { padding: 5px 14px; font-size: .85rem; font-family: inherit; cursor: pointer; }
.legend-foot .btn[hidden] { display: none; }
.service-table tr[hidden], details.chapter[hidden] { display: none; }
/* the legend folds away under a 'Tags and filters' bar, closed by default */
details.tag-panel { margin: 0 0 14px; background: var(--surface); border: 1px solid var(--border); border-radius: 12px; }
details.tag-panel > summary { display: flex; align-items: center; gap: 12px; flex-wrap: wrap; padding: 10px 16px; cursor: pointer; list-style: none;
  border-radius: 12px; font-weight: 700; transition: background .15s; }
details.tag-panel > summary::-webkit-details-marker { display: none; }
details.tag-panel > summary::before { content: "\\25B8"; font-size: 12px; color: var(--text-muted); transition: transform .15s; }
details.tag-panel[open] > summary::before { transform: rotate(90deg); }
details.tag-panel > summary:hover { background: var(--surface-2); }
details.tag-panel[open] > summary { border-radius: 12px 12px 0 0; }
.tag-panel-active { font-size: .85rem; font-weight: 600; color: var(--accent-text); }
.tag-panel-active[hidden], .tag-panel .btn[hidden] { display: none; }
details.tag-panel > summary .btn { margin-left: auto; padding: 4px 12px; font-size: .82rem; font-family: inherit; cursor: pointer; }
details.tag-panel[open] > summary .btn { display: none; }
.tag-panel .tag-legend { margin: 0; border: 0; border-top: 1px solid var(--border); border-radius: 0 0 12px 12px; background: none; }
"""
CSS_TAGS_DARK = """
.tag { --t-on: #0f1720; }
.tag-global { --t: #c4b5fd; } .tag-region { --t: #93c5fd; } .tag-az { --t: #5eead4; }
.tag-serverless { --t: #86efac; } .tag-managed { --t: #fcd34d; } .tag-self { --t: #fda4af; }
.tag-concept, .tag-feature, .tag-pricing, .tag-tool, .tag-program { --t: #94a3b8; }
"""

# "> Label: text" callouts: the label's first words pick the box colour
CALLOUTS = [("tip", ("exam tip", "tip", "exam")), ("remember", ("remember", "key point", "mnemonic")),
            ("careful", ("careful", "warning", "watch out", "trap", "don't confuse"))]
CSS_CALLOUT = """
/* callouts: Exam tip (amber), Remember (indigo), Careful (red), Note (grey) */
.tipbox { --tb: #b45309; --tb-bg: #fffbeb; --tb-line: #fde68a; margin: 12px 0 16px; padding: 12px 16px 12px 16px;
  background: var(--tb-bg); border: 1px solid var(--tb-line); border-left: 4px solid var(--tb); border-radius: 10px; }
.tipbox.remember { --tb: #4338ca; --tb-bg: #eef2ff; --tb-line: #c7d2fe; }
.tipbox.careful { --tb: #be123c; --tb-bg: #fff1f2; --tb-line: #fecdd3; }
.tipbox.note { --tb: #475569; --tb-bg: var(--surface-2); --tb-line: var(--border); }
.tipbox-label { display: flex; align-items: center; gap: 8px; font-weight: 700; color: var(--tb); margin-bottom: 4px; font-size: .95rem; }
.tipbox-label::before { content: "★"; display: inline-grid; place-items: center; width: 22px; height: 22px; border-radius: 6px;
  background: var(--tb); color: #fff; font-size: 12px; flex: none; }
.tipbox.remember .tipbox-label::before { content: "✓"; }
.tipbox.careful .tipbox-label::before { content: "!"; font-weight: 800; }
.tipbox.note .tipbox-label::before { content: "i"; font: italic 700 13px Georgia, serif; }
.tipbox p { margin: 0 0 6px; } .tipbox p:last-child { margin-bottom: 0; }
.prose .tipbox strong { --c: var(--tb); }

/* index: groups ("Foundations", "Compute", ...) fold; the numbered chapters inside always show their pages */
.toc-part-group { margin: 0 0 6px; }
.toc-part { display: flex; align-items: center; gap: 12px; padding: 10px 6px; margin: 0 -6px; border-radius: 8px; cursor: pointer;
  list-style: none; font-size: .8rem; font-weight: 800; letter-spacing: .12em; text-transform: uppercase; color: var(--accent-text);
  transition: background .15s; }
.toc-part::-webkit-details-marker { display: none; }
.toc-part:hover { background: var(--surface-2); }
.toc-part::before { content: "▸"; font-size: 12px; transition: transform .15s; }
.toc-part-group[open] > .toc-part::before { transform: rotate(90deg); }
.toc-part::after { content: ""; flex: 1; height: 2px; border-radius: 2px; background: var(--accent-soft); }
.toc-part-group[open] > .toc-part { margin-bottom: 4px; }
.toc-part-group > .toc-group:last-child { margin-bottom: 22px; }
.page .chapter-tools { margin: 0 0 14px; }

.toc-group { background: none; border: 0; border-radius: 0; box-shadow: none; padding: 0; margin: 0 0 14px; }
.toc-group > h2 { display: flex; align-items: baseline; gap: 14px; margin: 0; padding: 10px 4px 8px; border-bottom: 1px solid var(--border);
  font-size: 1.3rem; font-weight: 650; }
.toc-group .chap-num { font-size: .8rem; font-weight: 700;
  letter-spacing: .06em; color: var(--accent-text); background: var(--accent-soft); padding: 3px 9px; border-radius: 999px; }
.toc-group .toc-list { margin: 8px 0 4px 16px; padding-left: 22px; border-left: 2px solid var(--accent-soft); }
.toc-group .toc-list li { border-top: 0; padding: 0; }
.toc-group .toc-list li a { display: block; padding: 6px 10px; margin-left: -10px; border-radius: 8px; color: var(--text); transition: background .15s, color .15s; }
.toc-group .toc-list li a:hover { background: var(--accent-soft); color: var(--accent-text); text-decoration: none; }
@media (max-width: 600px) { .toc-group .toc-list { margin-left: 8px; padding-left: 14px; } }
"""
CSS_CALLOUT_DARK = """
.tipbox { --tb: #34d399; --tb-bg: #0b2a24; --tb-line: #14532d; }
.tipbox.remember { --tb: #7dd3fc; --tb-bg: #0c2233; --tb-line: #164e63; }
.tipbox.careful { --tb: #f87171; --tb-bg: #2a1215; --tb-line: #7f1d1d; }
.tipbox.note { --tb: #94a3b8; --tb-bg: #1a2633; --tb-line: #1f2d3d; }
.tipbox-label { font-family: var(--font-mono); font-size: .85rem; }
.tipbox-label::before { color: #0f1720; }
"""

# Theme: "study cards" in light mode, "console" in dark mode. Colours only change through the variables,
# so the sidebar, index, tables and SVG diagrams follow along.
DARK_VARS = """--bg: #0f1720; --surface: #131e2a; --surface-2: #1a2633; --text: #d7dee7; --text-muted: #8696a7;
  --border: #1f2d3d; --accent: #ff9f43; --accent-soft: #33261a; --accent-text: #ffb46b; --ok: #34d399; --ok-soft: #0b2a24;
  --shadow: 0 1px 2px rgba(0,0,0,.4); --shadow-hover: 0 2px 4px rgba(0,0,0,.45), 0 18px 40px -16px rgba(0,0,0,.8);"""
DARK_RULES = """
.note-card { --c: var(--accent); border-top-width: 1px; border-left: 3px solid var(--accent); border-radius: 8px; box-shadow: none; padding: 16px 22px 8px; }
.note-card h2 { font-size: 1.12rem; color: #fff; }
.note-card .num { color: var(--bg); border-radius: 5px; font: 700 12px/1 var(--font-mono); width: auto; height: auto; padding: 5px 7px; }
.prose strong { background: none; padding: 0; font: 600 .9em var(--font-mono); color: #7dd3fc; }
.prose th { font: 600 12px var(--font-mono); color: var(--accent); }
.prose tbody tr:nth-child(even) td { background: #121c27; }
.page-head h1 { color: #fff; }
.crumbs { font-family: var(--font-mono); font-size: 13px; }
"""
def _dark(rules):   # dark rules apply to the chosen dark theme, and to the system theme unless light was chosen
    pre = lambda s: ",\n".join(':root[data-theme="dark"] ' + x.strip() for x in s.split(","))
    pre2 = lambda s: ",\n".join(':root:not([data-theme="light"]) ' + x.strip() for x in s.split(","))
    blocks = [(sel, body) for sel, body in re.findall(r"([^{}]+)\{([^}]*)\}", rules)]
    a = "\n".join(f"{pre(s)} {{{b}}}" for s, b in blocks)
    b = "\n".join(f"  {pre2(s)} {{{b2}}}" for s, b2 in blocks)
    return a + "\n@media (prefers-color-scheme: dark) {\n" + b + "\n}\n"

CSS_THEME = """
/* ================= study cards (light) / console (dark) ================= */
:root {
  --bg: #f3f6fb; --surface: #ffffff; --surface-2: #eef2f7; --text: #1e293b; --text-muted: #64748b;
  --border: #e2e8f0; --accent: #4f46e5; --accent-soft: #e0e7ff; --accent-text: #4338ca; --ok: #15803d; --ok-soft: #dcfce7;
  --shadow: 0 1px 2px rgba(15,23,42,.04), 0 6px 20px -12px rgba(15,23,42,.18);
  --shadow-hover: 0 2px 4px rgba(15,23,42,.06), 0 18px 40px -16px rgba(15,23,42,.24);
  --font-serif: var(--font-sans);
}
:root[data-theme="dark"] { """ + DARK_VARS + """ }
@media (prefers-color-scheme: dark) { :root:not([data-theme="light"]) { """ + DARK_VARS + """ } }

.page-head h1 { letter-spacing: -.025em; font-weight: 750; }
.page-head { padding-bottom: 18px; }

/* each section is a card with a coloured top edge; the colour cycles through the page */
.note-card { --c: #6366f1; background: var(--surface); border: 1px solid var(--border); border-top: 4px solid var(--c);
  border-radius: 14px; box-shadow: var(--shadow); padding: 20px 24px 10px; margin: 0 0 16px; }
.note-card:nth-of-type(6n+2) { --c: #0ea5e9; } .note-card:nth-of-type(6n+3) { --c: #14b8a6; }
.note-card:nth-of-type(6n+4) { --c: #f59e0b; } .note-card:nth-of-type(6n+5) { --c: #ef4444; }
.note-card:nth-of-type(6n) { --c: #a855f7; }
.note-card.intro { --c: var(--border); }
.note-card > :first-child { margin-top: 0; }
.note-card > :last-child { margin-bottom: 10px; }
.note-card h2 { display: flex; align-items: center; gap: 12px; color: var(--text); font-size: 1.3rem; margin: 0 0 10px; }
.note-card .num { flex: none; display: inline-grid; place-items: center; width: 30px; height: 30px; border-radius: 9px;
  background: var(--c); color: #fff; font-size: .9rem; font-weight: 700; }
.note-card h3 { font-size: 1.08rem; margin: 22px 0 8px; }
.note-card h4 { font-size: .98rem; margin: 18px 0 6px; color: var(--text-muted); }
.note-card li::marker { color: var(--c); }

/* bold labels ("Scope:", "Payment Options:") become soft chips in the card's colour */
.prose strong { background: color-mix(in srgb, var(--c, var(--accent)) 14%, transparent); padding: 1px 6px; border-radius: 6px; font-weight: 650; }
.prose td strong, .prose h2 strong, .prose h3 strong { background: none; padding: 0; }

/* tables and diagrams inside a card */
.note-card .table-wrap, .note-card .diagram { background: var(--surface); }
.prose th { background: var(--accent-soft); color: var(--accent-text); text-transform: none; letter-spacing: 0; font-weight: 700; }
.prose td { border-bottom-color: var(--surface-2); }
""" + _dark(DARK_RULES)

def slug(t):
    t = re.sub(r"[^a-z0-9 _-]", "", re.sub(r"\[([^\]]+)\]\([^)]*\)", r"\1", t).lower())
    return t.strip().replace(" ", "-")

CUR_DIR = '.'

def convert(lines, title):
    out, i = [], 0
    uls, in_ol = [], False          # uls: indents of the open <ul>s
    def close():
        nonlocal in_ol
        while uls: out.append("</li></ul>"); uls.pop()
        if in_ol: out.append("</ol>"); in_ol = False
    first = True
    while i < len(lines):
        raw = lines[i].rstrip(); l = raw.strip()
        if not l: close(); i += 1; continue
        if l.startswith("```"):   # fenced code block; newlines become entities so page indentation cannot shift the code
            close(); code = []; i += 1
            while i < len(lines) and not lines[i].strip().startswith("```"): code.append(lines[i]); i += 1
            out.append("<pre><code>" + E("\n".join(code)).replace("\n", "&#10;") + "</code></pre>")
            first = False; i += 1; continue
        if l.startswith("Next Page:"): i += 1; continue   # the pager buttons replace it
        im = re.fullmatch(r"!\[(.*)\]\((.+\.svg)\)", l)
        if im:   # an SVG diagram kept next to the notes: drawn inline so it follows the light/dark theme
            close()
            svg = open(os.path.normpath(os.path.join(CUR_DIR, im.group(2))), encoding="utf-8").read().strip()
            svg = svg.replace("<svg ", '<svg class="diagram-svg" ', 1)
            out.append('<figure class="diagram">' + svg + '<figcaption>' + E(im.group(1)) + '</figcaption></figure>')
            first = False; i += 1; continue
        m = re.match(r"(#{1,3}) (.*)", raw)
        if m:
            close(); n = len(m.group(1)); t = m.group(2).strip()
            if first and n == 1 and t == title: first = False; i += 1; continue
            first = False
            nm = re.match(r"(\d+)\. (.*)", t) if n == 1 else None   # "1. EC2 On Demand": the number goes in a badge
            shown_t = f'<span class="num">{nm.group(1)}</span>{inline(nm.group(2))}' if nm else inline(t)
            out.append(f'<h{n+1} id="{slug(t)}">{shown_t}</h{n+1}>'); i += 1; continue
        first = False
        if l.startswith(">"):   # callout: "> Exam tip: ...", "> Remember: ...", "> **Careful, ...**: ..."; consecutive lines share one box
            close(); paras = []
            while i < len(lines) and lines[i].strip().startswith(">"):
                t = lines[i].strip()[1:].strip()
                if t: paras.append(t)
                i += 1
            if not paras: continue
            lm = re.match(r"\*\*(.+?)\*\*:\s*(.*)", paras[0]) or re.match(r"([A-Z][A-Za-z ]{1,24}):\s+(.*)", paras[0])
            label, paras[0] = (lm.group(1), lm.group(2)) if lm else ("Note", paras[0])
            low = label.lower()
            kind = next((k for k, words in CALLOUTS if any(low.startswith(w) for w in words)), "note")
            if kind == "note" and lm and not lm.group(0).startswith("**"):   # an ordinary "Word: text" line, not a label
                label, paras[0] = "Note", lm.group(0)
            out.append(f'<aside class="tipbox {kind}"><div class="tipbox-label">{inline(label)}</div>'
                       + "".join(f"<p>{inline(p)}</p>" for p in paras if p) + "</aside>")
            continue
        if raw.startswith("|"):
            close(); rows = []
            while i < len(lines) and lines[i].startswith("|"):
                cells = [c.strip().replace("\\|", "|") for c in re.split(r"(?<!\\)\|", lines[i].strip().strip("|"))]
                if not all(re.fullmatch(r"-+", c) for c in cells): rows.append(cells)
                i += 1
            t = '<div class="table-wrap">\n<table>\n<thead><tr>' + "".join(f"<th>{inline(c)}</th>" for c in rows[0]) + "</tr></thead>\n<tbody>\n"
            tagcol = len(rows[0]) - 1 if rows[0][-1] == "Tags" else None
            for r in rows[1:]: t += "<tr>" + "".join(f'<td class="tags">{tags_html(c)}</td>' if j == tagcol else f"<td>{inline(c)}</td>" for j, c in enumerate(r)) + "</tr>\n"
            out.append(t + "</tbody>\n</table>\n</div>"); continue
        m = re.match(r"( *)- (.*)", raw)
        if m:
            if in_ol: out.append("</ol>"); in_ol = False
            n = len(m.group(1))
            if not uls: out.append("<ul>"); uls.append(n)
            elif n > uls[-1]: out.append("<ul>"); uls.append(n)
            else:
                while len(uls) > 1 and n < uls[-1]: out.append("</li></ul>"); uls.pop()
                out.append("</li>")
            out.append(f"<li>{inline(m.group(2))}"); i += 1; continue
        m = re.match(r"\d+\. (.*)", l)
        if m:
            while uls: out.append("</li></ul>"); uls.pop()
            if not in_ol: out.append("<ol>"); in_ol = True
            out.append(f"<li>{inline(m.group(1))}</li>"); i += 1; continue
        close(); out.append(f"<p>{inline(l)}</p>"); i += 1
    close()
    return "\n".join(out)

MENU = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><path d="M4 6h16M4 12h16M4 18h16"/></svg>'
MOON = '<svg class="i-moon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M21 12.8A9 9 0 1 1 11.2 3a7 7 0 0 0 9.8 9.8z"/></svg>'
SUN = '<svg class="i-sun" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M2 12h2M20 12h2M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4"/></svg>'

ICON_EXPAND = '<svg viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M4 6l4-4 4 4M4 10l4 4 4-4"/></svg>'
ICON_COLLAPSE = '<svg viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M4 2l4 4 4-4M4 14l4-4 4 4"/></svg>'
FOLD_TOOLS = ('<div class="fold-tools" role="group" aria-label="Open or close every section">'
              f'<button type="button" data-chapters="expand" title="Expand all">{ICON_EXPAND}<span>Expand all</span></button>'
              f'<button type="button" data-chapters="collapse" title="Collapse all">{ICON_COLLAPSE}<span>Collapse all</span></button></div>')
CSS_FOLD = """
/* Expand all / Collapse all: one small two-part control on the title row */
.title-row { display: flex; align-items: center; justify-content: space-between; gap: 8px 20px; flex-wrap: wrap; }
.title-row h1 { min-width: 0; }
.fold-tools { display: inline-flex; flex: none; border: 1px solid var(--border); border-radius: 999px; overflow: hidden; background: var(--surface); }
.fold-tools button { display: inline-flex; align-items: center; gap: 6px; padding: 6px 12px; border: 0; background: none; cursor: pointer;
  font: 600 .8rem/1 var(--font-sans); color: var(--text-muted); transition: background .15s, color .15s; }
.fold-tools button + button { border-left: 1px solid var(--border); }
.fold-tools button:hover { background: var(--surface-2); color: var(--text); }
.fold-tools svg { width: 13px; height: 13px; }
"""

def code_suffix(cfg):   # " (CLF-C02)" for subjects that have an exam code
    return f" ({cfg['CODE']})" if cfg.get("CODE") else ""

def shell(up, title, crumbs, head_extra, body, sidebar=True, doc_title=None, title_extra=""):
    doc_title = doc_title or title
    root = up + "/../.."
    return f'''<!doctype html>
<html lang="en" data-course-root="{up}">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{doc_title} | {cfg['TITLE']}{code_suffix(cfg)}</title>
  <meta name="description" content="{doc_title}, from the course notes.">
  <link rel="stylesheet" href="{root}/assets/style.css">
  <script src="{up}/nav.js" defer></script>
  <script src="{root}/assets/app.js" defer></script>
</head>
<body>

  <header class="topbar">
    <div class="topbar-left">
      <button class="icon-btn" data-nav-toggle type="button" aria-label="Show or hide the page list" aria-controls="sidebar">
        {MENU}
      </button>
      <a class="brand" href="{root}/index.html" title="All notes">
        <span class="brand-mark" aria-hidden="true">N</span>
        <span>Study Notes</span>
      </a>
    </div>
    <button class="icon-btn" data-theme-toggle type="button" aria-label="Toggle light and dark theme">
      {MOON}
      {SUN}
    </button>
  </header>

  <div class="layout">
    <nav class="sidebar" id="sidebar" data-sidebar aria-label="Course pages"></nav>

    <main class="page">

      <div class="page-head">
        <div class="crumbs">{crumbs}</div>
        <div class="title-row"><h1>{title}</h1>{title_extra}</div>
      </div>

      <div class="prose">

{body}

        <nav class="page-nav" data-pager aria-label="Previous and next page">
          <a class="btn secondary pager-index" href="{up}/index.html">Index</a>
        </nav>

      </div>
    </main>
  </div>

  <footer class="page footer">
    Personal study notes.
  </footer>

</body>
</html>
'''

for f in ("style.css", "app.js"):
    os.makedirs(ASSETS, exist_ok=True)
    shutil.copy(f"{BASE}/tools/base/{f}", f"{ASSETS}/{f}")
js = open(f"{ASSETS}/app.js", encoding="utf-8").read()
GROUP_OLD = """        var label = document.createElement('div');
        label.className = 'sb-label';
        label.textContent = it.group;
        li.appendChild(label);
        li.appendChild(build(it.items));"""
GROUP_NEW = """        var label = document.createElement('button');
        label.type = 'button';
        label.className = 'sb-label sb-toggle';
        label.textContent = it.group;
        var gl = build(it.items);
        li.appendChild(label);
        li.appendChild(gl);
        groups.push({ btn: label, list: gl });
        label.addEventListener('click', function (b, l) { return function () { setOpen(b, l, l.hidden); }; }(label, gl));"""
BUILD_OLD = "  holder.appendChild(build(nav.items));\n"
BUILD_NEW = """  holder.appendChild(build(nav.items));
  // Section groups: the one holding the current page is open, the others are collapsed (all open on the index).
  var current = holder.querySelector('[aria-current]');
  groups.forEach(function (g) { setOpen(g.btn, g.list, !current || !!g.list.querySelector('[aria-current]')); });
"""
for a, b in [(GROUP_OLD, GROUP_NEW), (BUILD_OLD, BUILD_NEW), ("  var flat = [];\n", "  var flat = [];\n  var groups = [];\n"),
             ("link(flat[i - 1], 'btn secondary',", "link(flat[i - 1], 'btn secondary pager-prev',"),
             ("link(flat[i + 1], 'btn',", "link(flat[i + 1], 'btn pager-next',")]:
    assert js.count(a) == 1, a
    js = js.replace(a, b)
js += """
// Expand all / Collapse all for pages with collapsible chapters.
document.addEventListener('click', function (e) {
  var b = e.target.closest('[data-chapters]');
  if (!b) return;
  var open = b.getAttribute('data-chapters') === 'expand';
  document.querySelectorAll('details.chapter, details.toc-part-group').forEach(function (d) { d.open = open; });
});
"""
js += """
// All Amazon Services: legend tags filter the table rows (one scope tag and one management tag can combine).
(function () {
  var legend = document.querySelector('.tag-legend');
  if (!legend) return;
  var panel = legend.closest('.tag-panel') || legend;
  var barText = panel.querySelector('[data-tag-summary]');
  var groups = { global: 'scope', region: 'scope', az: 'scope', self: 'mgmt', managed: 'mgmt', serverless: 'mgmt',
                 concept: 'kind', feature: 'kind', pricing: 'kind', tool: 'kind', program: 'kind' };
  var labels = {};
  legend.querySelectorAll('[data-tag-filter]').forEach(function (b) { labels[b.dataset.tagFilter] = b.textContent; });
  var active = { scope: null, mgmt: null, kind: null };
  var status = legend.querySelector('[data-tag-status]');
  var hint = status.innerHTML;
  var clears = panel.querySelectorAll('[data-tag-clear]');
  var saved = null;   // which chapters were open before filtering
  var chapters = Array.prototype.slice.call(document.querySelectorAll('details.chapter'));
  function apply() {
    var on = active.scope || active.mgmt || active.kind;
    if (on && !saved) saved = chapters.map(function (d) { return d.open; });
    var shown = 0, total = 0;
    chapters.forEach(function (d, i) {
      var any = false;
      d.querySelectorAll('tbody tr').forEach(function (tr) {
        var cell = tr.querySelector('td.tags');
        if (cell && cell.querySelector('.tag')) total++;
        var ok = ['scope', 'mgmt', 'kind'].every(function (g) { return !active[g] || (cell && cell.querySelector('.tag-' + active[g])); });
        tr.hidden = on ? !ok : false;
        if (ok && on) { any = true; shown++; }
      });
      d.hidden = on ? !any : false;
      if (on && any) d.open = true;
      if (!on && saved) d.open = saved[i];
    });
    if (!on) saved = null;
    legend.querySelectorAll('[data-tag-filter]').forEach(function (b) {
      b.setAttribute('aria-pressed', active[groups[b.dataset.tagFilter]] === b.dataset.tagFilter);
    });
    legend.querySelectorAll('.legend-group').forEach(function (g) {
      g.classList.toggle('has-active', !!g.querySelector('[aria-pressed="true"]'));
    });
    clears.forEach(function (c) { c.hidden = !on; });
    var picked = [active.scope, active.mgmt, active.kind].filter(Boolean).map(function (k) { return labels[k]; }).join(' + ');
    if (barText) { barText.hidden = !on; barText.textContent = on ? picked + ', ' + shown + ' rows' : ''; }
    status.innerHTML = on
      ? 'Showing <strong>' + shown + '</strong> of ' + total + ' rows: <strong>' +
        [active.scope, active.mgmt, active.kind].filter(Boolean).map(function (k) { return labels[k]; }).join(' + ') + '</strong>'
      : hint;
  }
  panel.addEventListener('click', function (e) {
    var b = e.target.closest('[data-tag-filter]');
    if (b) { var k = b.dataset.tagFilter, g = groups[k]; active[g] = active[g] === k ? null : k; apply(); return; }
    if (e.target.closest('[data-tag-clear]')) { e.preventDefault(); active.scope = active.mgmt = active.kind = null; apply(); }
  });
})();
"""
open(f"{ASSETS}/app.js", "w", encoding="utf-8").write(js)
with open(f"{ASSETS}/style.css", "a") as f:
    f.write("\n/* h4 for third-level headings in the Fresh-notes pages */\n.prose h4 { font-family: var(--font-serif, Georgia, serif); font-size: 1.05rem; margin: 20px 0 6px; }\n/* section headings in the accent teal */\n.prose h2 { color: var(--accent-text); }\n" + CSS_PAGER + CSS_COLLAPSE + CSS_CHAPTER + CSS_PENDING + CSS_THEME + CSS_CALLOUT + _dark(CSS_CALLOUT_DARK) + CSS_TAGS + _dark(CSS_TAGS_DARK) + CSS_FOLD)

CSS_LANDING = """
/* landing page (index.html): gradient header and footer; every rule is scoped to .landing */
.landing { --grad: linear-gradient(100deg, #0e1827 0%, #14243a 20%, #1d3558 55%, #2d476d 72%, #42618c 100%);
  --accent: #2d476d; --accent-text: #1d3558; --accent-soft: #e1e8f3; --page-edge: max(24px, calc((100% - 1040px) / 2 + 24px));
  min-height: 100vh; display: flex; flex-direction: column; background-repeat: no-repeat;
  background-image: radial-gradient(900px 320px at 50% 40px, rgba(45,71,109,.10), transparent 70%); }
.landing main { width: 100%; flex: 1; }

/* slim header and footer, lined up with the page column */
.landing .topbar { padding: 6px var(--page-edge); background: var(--grad); color: #fff; border: 0; box-shadow: 0 4px 14px -8px rgba(15,23,42,.55); }
.landing .topbar .brand { font-size: .95rem; }
.landing .brand-mark { width: 24px; height: 24px; border-radius: 7px; font-size: 13px; background: rgba(255,255,255,.22); color: #fff; }
.landing .topbar .icon-btn { width: 30px; height: 30px; border-radius: 8px; background: rgba(255,255,255,.14); border-color: rgba(255,255,255,.3); color: #fff; }
.landing .topbar .icon-btn:hover { background: rgba(255,255,255,.28); }
.landing .topbar :focus-visible { outline-color: #fff; }
.landing .footer { max-width: none; width: 100%; margin: 0; padding: 10px var(--page-edge); background: var(--grad); color: #fff; border: 0; font-size: 13px; }

.landing .hero { padding: 40px 0 16px; }
.landing .hero h1 { width: fit-content; font-size: clamp(2.4rem, 5vw, 3.4rem); letter-spacing: -.03em; font-weight: 800; margin: 0 0 8px; color: var(--accent-text); }
.landing .section-label { display: flex; align-items: center; gap: 12px; color: var(--accent-text); font-weight: 800; letter-spacing: .12em; }
.landing .section-label::after { content: ""; flex: 1; height: 2px; border-radius: 2px; background: var(--grad); opacity: .3; }

.landing .course-grid { grid-template-columns: repeat(auto-fill, minmax(320px, 1fr)); padding-bottom: 48px; }
.landing .course-card { min-height: 0; overflow: hidden; padding-top: 30px; }
.landing .course-card::before { content: ""; position: absolute; inset: 0 0 auto; height: 5px; background: var(--grad); }
.landing .course-icon { font-size: 14px; font-weight: 800; letter-spacing: .04em; background: var(--grad); color: #fff; }
.landing .chip { color: var(--accent-text); font-weight: 600; background: var(--accent-soft); border-color: transparent; }
.landing .open-link { align-self: flex-start; margin-top: 4px; padding: 8px 18px; border-radius: 999px; font-size: .92rem; background: var(--grad); color: #fff; }

@media (max-width: 600px) {
  .landing { --page-edge: 16px; }
  .landing .hero { padding: 28px 0 8px; }
}
"""
CSS_LANDING_DARK = """
.landing { --grad: linear-gradient(100deg, #0e1827 0%, #14243a 20%, #1d3558 55%, #2d476d 72%, #42618c 100%);
  --accent: #7d9cc9; --accent-text: #a9c0e0; --accent-soft: #1a2b45;
  background-image: radial-gradient(900px 320px at 50% 40px, rgba(66,97,140,.10), transparent 70%); }
"""
with open(f"{ASSETS}/style.css", "a") as f:
    f.write(CSS_LANDING + _dark(CSS_LANDING_DARK))

cards = {}
for folder, cfg in SUBJECTS:
    MD, OUT = f"{BASE}/{folder}/md", f"{BASE}/{folder}/html"
    SECTIONS, PARTS = cfg["SECTIONS"], cfg["PARTS"]
    n_chap = len(SECTIONS); n_pages = sum(len(p) for _, _, _, p in SECTIONS)
    for label, mdf, SEC, PAGES in SECTIONS:
        os.makedirs(f"{OUT}/{SEC}", exist_ok=True)
        for pg in PAGES:
            fn, title = pg[0], pg[1]
            shown = pg[2] if len(pg) > 2 else title
            CUR_DIR = f"{MD}/{mdf}"
            lines = open(f"{MD}/{mdf}/{fn}.md", encoding="utf-8").read().split("\n")
            body = convert(lines, title)
            if fn in COLLAPSIBLE:
                body = body.replace('<div class="table-wrap">', '<div class="table-wrap service-table">')
            if fn in COLLAPSIBLE:   # each chapter (h2 and what follows) folds away; closed by default
                chunks = [c for c in re.split(r'(?=<h2 )', body) if c.strip()]
                body = (TAG_LEGEND if 'class="tags"' in body else "") + "\n".join(re.sub(r'^(<h2 .*?</h2>)', r'<details class="chapter"><summary>\1</summary>', c, count=1, flags=re.S) + "\n</details>" for c in chunks)
            else:   # study cards: the intro and each section (an h2 and what follows) sit in their own card
                chunks = [c for c in re.split(r'(?=<h2 )', body) if c.strip()]
                body = "\n".join(('<section class="note-card">' if c.startswith("<h2 ") else '<section class="note-card intro">') + "\n" + c.strip() + "\n</section>" for c in chunks)
            body = "\n".join("      " + l if l.strip() else l for l in body.split("\n"))
            crumbs = f'<a href="../index.html">Index</a> / ' + (f"{label} / " if label != shown else "") + shown
            doc_title = f"{label}: {shown}" if shown == "Overview" else shown
            open(f"{OUT}/{SEC}/{fn}.html", "w", encoding="utf-8").write(shell("..", shown, crumbs, "", body, doc_title=doc_title, title_extra=FOLD_TOOLS if fn in COLLAPSIBLE else ""))
            print("wrote", SEC, fn)

    groups = ",\n".join(
        f'    {{ group: "{label}", items: [\n' + ",\n".join(f'      {{ title: "{t}", href: "{SEC}/{fn}.html" }}' for fn, t in [(p[0], p[2] if len(p) > 2 else p[1]) for p in PAGES]) + "\n    ] }"
        for label, _, SEC, PAGES in SECTIONS)
    open(f"{OUT}/nav.js", "w").write(f'''// Page list for the sidebar and previous/next links.
window.COURSE_NAV = {{
  title: "{cfg["NAV_TITLE"]}",
  home: "index.html",
  items: [
    {{ title: "Index", href: "index.html" }},
{groups}
  ]
}};
''')

    assert set(PARTS) <= {s[0] for s in SECTIONS}, set(PARTS) - {s[0] for s in SECTIONS}
    def _chapter(n, label, SEC, PAGES):   # a chapter on the index: numbered title, then its pages (always shown)
        links = "\n".join(f'            <li><span><a href="{SEC}/{fn}.html">{t}</a></span></li>' for fn, t in [(p[0], p[2] if len(p) > 2 else p[1]) for p in PAGES])
        return f'        <div class="toc-group">\n          <h2><span class="chap-num">{n:02d}</span>{label}</h2>\n          <ul class="toc-list">\n{links}\n          </ul>\n        </div>'
    _parts = []   # [(group heading, [chapters])], in SECTIONS order
    for n, (label, _, SEC, PAGES) in enumerate(SECTIONS, 1):
        if label in PARTS or not _parts: _parts.append((PARTS.get(label, ""), []))
        _parts[-1][1].append(_chapter(n, label, SEC, PAGES))
    secs = ("\n\n".join(f'      <details class="toc-part-group" open>\n        <summary class="toc-part">{h}</summary>\n' + "\n".join(ch) + '\n      </details>' for h, ch in _parts))
    pend = "\n".join(f"          <li>{t}</li>" for t in PENDING)
    pend_section = ('\n      <section class="pending">\n        <h2>Still to write</h2>\n        <p>Chapters of the course that have no notes yet.</p>\n        <ul>\n' + pend + '\n        </ul>\n      </section>\n') if PENDING else ""
    open(f"{OUT}/index.html", "w", encoding="utf-8").write(f'''<!doctype html>
<html lang="en" data-course-root=".">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Index | {cfg['TITLE']}{code_suffix(cfg)}</title>
  <meta name="description" content="Index of the {cfg['TITLE']} notes.">
  <link rel="stylesheet" href="../../assets/style.css">
  <script src="nav.js" defer></script>
  <script src="../../assets/app.js" defer></script>
</head>
<body>

  <header class="topbar">
    <div class="topbar-left">
      <button class="icon-btn" data-nav-toggle type="button" aria-label="Show or hide the page list" aria-controls="sidebar">
        {MENU}
      </button>
      <a class="brand" href="../../index.html" title="All notes">
        <span class="brand-mark" aria-hidden="true">N</span>
        <span>Study Notes</span>
      </a>
    </div>
    <button class="icon-btn" data-theme-toggle type="button" aria-label="Toggle light and dark theme">
      {MOON}
      {SUN}
    </button>
  </header>

  <div class="layout">
    <nav class="sidebar" id="sidebar" data-sidebar aria-label="Course pages"></nav>

    <main class="page">

      <div class="page-head">
        <div class="crumbs">Index</div>
        <div class="title-row"><h1>Index</h1>{FOLD_TOOLS}</div>
      </div>

{secs}
{pend_section}
    </main>
  </div>

  <footer class="page footer">
    Personal study notes.
  </footer>

</body>
</html>
''')
    # subjects with the same LABEL share one heading on the landing page
    cards.setdefault(cfg["LABEL"], (folder, []))[1].append(f"""      <a class="course-card" href="{folder}/html/index.html">
        <div class="course-icon" aria-hidden="true">{cfg["ICON"]}</div>
        <h2>{cfg["TITLE"]}</h2>
        <p>{cfg["BLURB"]}</p>
        <div class="course-meta">
          {f'<span class="chip">{cfg["CODE"]}</span>' if cfg.get("CODE") else ""}
          <span class="chip">{n_chap} chapters</span>
          <span class="chip">{n_pages} pages</span>
        </div>
        <span class="open-link">Open notes <span class="arrow" aria-hidden="true">→</span></span>
      </a>
""")

# ---------- Landing page: index.html, one card per subject ----------
def section(label, folder, items):
    return (f'    <h2 class="section-label" id="{folder}-notes">{label}</h2>\n\n'
            '    <div class="course-grid">\n' + "".join(items) + '    </div>\n')
open(f"{BASE}/index.html", "w", encoding="utf-8").write(f"""<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Notes</title>
  <meta name="description" content="Study notes, one section per subject.">
  <link rel="stylesheet" href="assets/style.css">
  <script src="assets/app.js" defer></script>
</head>
<body class="landing">

  <header class="topbar">
    <a class="brand" href="index.html">
      <span class="brand-mark" aria-hidden="true">N</span>
      <span>Study Notes</span>
    </a>
    <button class="icon-btn" data-theme-toggle type="button" aria-label="Toggle light and dark theme">
      {MOON}
      {SUN}
    </button>
  </header>

  <main class="wrap">

    <section class="hero">
      <h1>Notes</h1>
    </section>

{"".join(chr(10) + section(label, *v) for label, v in cards.items())}
  </main>

  <footer class="wrap footer">
    Study notes.
  </footer>

</body>
</html>
""")
print("wrote index.html")
