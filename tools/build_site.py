"""Build the CoLearning Wiki website from the Markdown files of this repository.

Usage:   python tools/build_site.py REPO_DIR OUT_DIR
Needs:   pip install markdown

Sections
  1. Settings      every name, address and number used below
  2. Markdown      turning Markdown into HTML
  3. Entries       reading one entry: title, kind, lead, quiz cards, links to other entries
  4. Map           where each entry sits on the map
  5. Page shell    header, sidebar, tabs and footer around the content
  6. Pages         entries, main page, references page, study page, data for the scripts
  7. Link check    every internal link must point to a page that was built
"""
import datetime, html, json, math, os, random, re, shutil, sys
import markdown

# ---------------------------------------------------------------- 1. Settings
SITE_NAME = "CoLearning Wiki"
REPO_URL = "https://github.com/MariosTsatsos/CoLearning-Wiki"
BRANCH = "main"
MARKDOWN_EXTENSIONS = ["tables", "footnotes", "toc", "sane_lists"]
MIN_HEADINGS_FOR_CONTENTS = 3      # a contents box appears from this many sections
SEARCH_SUMMARY_CHARS = 220         # length of the text kept per entry for the search box
MAP_WIDTH, MAP_HEIGHT = 1000, 640  # size of the map drawing
MAP_ROUNDS = 400                   # rounds of the loop that spreads the entries out
MAP_SEED = 7                       # fixed, so the map looks the same on every build
SITE_FILES = ("style.css", "app.js",                       # files copied as they are from tools/site/
              "logo.svg", "logo-xmas.svg",                  # the logo and its Christmas version (drawings)
              "favicon.ico", "favicon-xmas.ico",            # browser tab icons, made by tools/make_icons.py
              "icon-180.png", "icon-xmas-180.png")          # phone home-screen icons, made by tools/make_icons.py
MAP_LABEL_CHARS = 30               # longer titles are shortened on the map
MAP_LABEL_WIDTH, MAP_LABEL_HEIGHT = 190, 56   # room kept free around each entry for its label
MAP_LABEL_ROUNDS = 200             # rounds of the loop that separates overlapping labels
HERE = os.path.dirname(os.path.abspath(__file__))

# ---------------------------------------------------------------- 2. Markdown
def to_html(text):
    """Markdown to HTML. Returns the HTML and the list of section headings."""
    md = markdown.Markdown(extensions=MARKDOWN_EXTENSIONS)
    return md.convert(text), md.toc_tokens

def inline(text):
    """One line of Markdown to HTML, without the surrounding paragraph."""
    return re.sub(r"^<p>|</p>$", "", markdown.markdown(text.strip()))

def fix_links(page_html):
    """Links between Markdown files become links between built pages."""
    page_html = re.sub(r'href="(\.\./)?README\.md(#[^"]*)?"', lambda m: f'href="{m.group(1) or ""}index.html{m.group(2) or ""}"', page_html)
    return re.sub(r'href="(?!https?:)([^"#]+)\.md(#[^"]*)?"', lambda m: f'href="{m.group(1)}.html{m.group(2) or ""}"', page_html)

def plain(text):
    """Markdown paragraph to plain text, for the search box."""
    text = re.sub(r"\[\^[^\]]+\]", "", text)
    text = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", text)
    return re.sub(r"[*`]", "", text).strip()

# ---------------------------------------------------------------- 3. Entries
def read_entry(slug, text):
    """Splits one entry file into the parts the site needs."""
    title = re.search(r"^# (.+)$", text, flags=re.M).group(1).strip()
    kind = re.search(r"^\| \*\*Kind\*\* \| (.+?) \|$", text, flags=re.M)
    body = re.sub(r"^# .+\n", "", text, count=1)                                   # the title goes into the shell
    body = re.sub(r"^\[Main page\]\([^)]*\) \| \[References\]\([^)]*\)\s*$", "", body, flags=re.M)
    cards = []
    quiz = re.search(r"^## Quiz\n(.*?)(?=^## )", body, flags=re.S | re.M)
    if quiz:                                                                       # "- **Q:** ... / **A:** ..." pairs become flashcards
        cards = [(inline(q), inline(a)) for q, a in re.findall(r"^- \*\*Q:\*\* (.+?)\s*\n\s+\*\*A:\*\* (.+?)\s*$", quiz.group(1), flags=re.M)]
        body = body.replace(quiz.group(0), "## Quiz\n\n<!-- quiz -->\n\n", 1)
    if "## Sources" in body and "[^" in body:                                      # numbered references sit above the source list
        body = body.replace("## Sources", "## References\n\n///Footnotes Go Here///\n\n## Sources", 1)
    lead = next((p for p in body.split("\n\n") if p.strip() and not p.lstrip().startswith(("<!--", "|", "#", "["))), "")
    links = set(re.findall(r"\]\(([a-z0-9-]+)\.md\)", text)) - {slug}
    return {"slug": slug, "title": title, "kind": kind.group(1) if kind else "Other", "body": body,
            "cards": cards, "lead": plain(lead)[:SEARCH_SUMMARY_CHARS], "links": links}

def cards_html(entry):
    if not entry["cards"]:
        return ""
    items = "".join(f'<details class="card" data-i="{i}"><summary>{q}</summary><div class="ans">{a}</div></details>'
                    for i, (q, a) in enumerate(entry["cards"]))
    return f'<div class="cards" data-slug="{entry["slug"]}">{items}</div><p class="small">Questions written by Claude from the statements above. Your answers are saved in this browser only.</p>'

# ---------------------------------------------------------------- 4. Map
def map_positions(n, edges):
    """Spreads n points out: linked points pull together, all points push apart. Same result on every build."""
    rnd = random.Random(MAP_SEED)
    w, h, pad = MAP_WIDTH, MAP_HEIGHT, 70
    pos = [[rnd.uniform(pad, w - pad), rnd.uniform(pad, h - pad)] for _ in range(n)]
    ideal = 0.85 * math.sqrt((w * h) / max(n, 1))                                  # the distance two linked points settle at
    for step in range(MAP_ROUNDS):
        move = [[0.0, 0.0] for _ in range(n)]
        for i in range(n):
            for j in range(i + 1, n):
                dx, dy = pos[i][0] - pos[j][0], pos[i][1] - pos[j][1]
                d = max(math.hypot(dx, dy), 1.0)
                push = ideal * ideal / d
                move[i][0] += dx / d * push; move[i][1] += dy / d * push
                move[j][0] -= dx / d * push; move[j][1] -= dy / d * push
        for i, j in edges:
            dx, dy = pos[i][0] - pos[j][0], pos[i][1] - pos[j][1]
            d = max(math.hypot(dx, dy), 1.0)
            pull = d * d / ideal
            move[i][0] -= dx / d * pull; move[i][1] -= dy / d * pull
            move[j][0] += dx / d * pull; move[j][1] += dy / d * pull
        heat = (w / 12) * (1 - step / MAP_ROUNDS)                                  # points move less as the loop goes on
        for i in range(n):
            move[i][0] += (w / 2 - pos[i][0]) * 0.02; move[i][1] += (h / 2 - pos[i][1]) * 0.02   # gentle pull to the middle
            d = max(math.hypot(*move[i]), 1.0)
            pos[i][0] = min(w - pad, max(pad, pos[i][0] + move[i][0] / d * min(d, heat)))
            pos[i][1] = min(h - pad - 20, max(pad / 2, pos[i][1] + move[i][1] / d * min(d, heat)))
    for _ in range(MAP_LABEL_ROUNDS):                                             # then move apart any two entries whose labels would overlap
        moved = False
        for i in range(n):
            for j in range(i + 1, n):
                dx, dy = pos[j][0] - pos[i][0], pos[j][1] - pos[i][1]
                over_x, over_y = MAP_LABEL_WIDTH - abs(dx), MAP_LABEL_HEIGHT - abs(dy)
                if over_x <= 0 or over_y <= 0:
                    continue
                moved = True
                if over_y < over_x:                                               # the smaller shift wins
                    shift = over_y / 2 * (1 if dy >= 0 else -1)
                    pos[i][1] -= shift; pos[j][1] += shift
                else:
                    shift = over_x / 2 * (1 if dx >= 0 else -1)
                    pos[i][0] -= shift; pos[j][0] += shift
        for q in pos:
            q[0] = min(w - pad, max(pad, q[0])); q[1] = min(h - pad / 2 - 20, max(pad / 2, q[1]))
        if not moved:
            break
    return pos

def map_svg(entries, edges, pos, kinds):
    e = html.escape
    degree = [sum(1 for a, b in edges if i in (a, b)) for i in range(len(entries))]
    lines = "".join(f'<line x1="{pos[a][0]:.0f}" y1="{pos[a][1]:.0f}" x2="{pos[b][0]:.0f}" y2="{pos[b][1]:.0f}" data-a="{entries[a]["slug"]}" data-b="{entries[b]["slug"]}"/>'
                    for a, b in edges)
    nodes = ""
    for i, en in enumerate(entries):
        r = min(22, 8 + 1.5 * degree[i])
        label = re.sub(r"\s*\(.*\)$", "", en["title"])
        label = label if len(label) <= MAP_LABEL_CHARS else label[:MAP_LABEL_CHARS - 1] + "…"
        nodes += (f'<a href="concepts/{en["slug"]}.html" class="node kind-{kinds.index(en["kind"])}" data-s="{en["slug"]}"><title>{e(en["title"])}</title>'
                  f'<circle cx="{pos[i][0]:.0f}" cy="{pos[i][1]:.0f}" r="{r:.0f}"/><text x="{pos[i][0]:.0f}" y="{pos[i][1] + r + 15:.0f}">{e(label)}</text></a>')
    legend = "".join(f'<span class="key kind-{i}"><i></i>{e(k)}</span>' for i, k in enumerate(kinds))
    return (f'<svg id="mapsvg" viewBox="0 0 {MAP_WIDTH} {MAP_HEIGHT}" role="img" aria-label="Map of the entries"><g class="edges">{lines}</g><g class="nodes">{nodes}</g></svg>'
            f'<p class="legend">{legend}<span class="key"><i class="ring"></i>not read yet</span><span class="key"><i class="full"></i>read</span></p>'
            '<p class="small">A line joins two entries when one links to the other. Larger circles have more links. Click a circle to open the entry.</p>')

# ---------------------------------------------------------------- 5. Page shell
def shell(root, title, body, entries, source_path, slug=""):
    """Wraps page content in the header, sidebar, tabs and footer. root is '' or '../'."""
    e = html.escape
    side = "".join(f'<li><a href="{root}concepts/{en["slug"]}.html" data-s="{en["slug"]}">{e(en["title"])}</a></li>' for en in entries)
    tabs = ""
    if source_path:
        tabs = (f'<div class="tabs"><span>Article</span><a href="{REPO_URL}/edit/{BRANCH}/{source_path}">Edit</a>'
                f'<a href="{REPO_URL}/commits/{BRANCH}/{source_path}">History</a></div>')
    read_button = '<button id="mark-read" class="btn" type="button">Mark as read</button>' if slug else ""
    built = datetime.date.today().isoformat()
    page_title = e(title) if title == SITE_NAME else e(title) + " - " + SITE_NAME
    return f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{page_title}</title><link rel="stylesheet" href="{root}style.css">
<link id="icon-ico" rel="icon" href="{root}favicon.ico" sizes="48x48"><link id="icon-svg" rel="icon" type="image/svg+xml" href="{root}logo.svg"><link id="icon-touch" rel="apple-touch-icon" href="{root}icon-180.png"></head>
<body data-root="{root}" data-slug="{slug}">
<header class="top"><a class="brand" href="{root}index.html"><img id="logo" class="mark" src="{root}logo.svg" width="40" height="40" alt=""><span class="name">{SITE_NAME}</span></a>
<div class="search"><input id="q" type="search" placeholder="Search the wiki" autocomplete="off" aria-label="Search the wiki"><ul id="hits"></ul></div></header>
<div class="frame"><nav class="side">
<h3>Navigation</h3><ul><li><a href="{root}index.html">Main page</a></li><li><a href="{root}index.html#map">Map</a></li><li><a href="{root}study.html">Flashcards</a></li><li><a href="{root}references.html">References</a></li></ul>
<h3>Your progress</h3><div id="pmini" class="pmini"></div>
<h3>Entries</h3><ul id="side-entries">{side}</ul>
<h3>Contribute</h3><ul><li><a href="{REPO_URL}">Repository on GitHub</a></li><li><a href="{REPO_URL}/new/{BRANCH}/concepts">Add an entry</a></li></ul>
</nav>
<main>{tabs}<h1 class="title">{e(title)}</h1><div class="sub">From the {SITE_NAME} {read_button}</div>
{body}
</main></div>
<footer>Built on {built} from the <a href="{REPO_URL}">CoLearning-Wiki repository</a>. Statements are cited to their sources. Sections marked "Added by Claude" are additions.</footer>
<script src="{root}data.js"></script><script src="{root}app.js"></script></body></html>
"""

def contents_box(tokens):
    if len(tokens) < MIN_HEADINGS_FOR_CONTENTS:
        return ""
    items = "".join(f'<li><a href="#{t["id"]}">{html.escape(t["name"])}</a></li>' for t in tokens)
    return f'<div class="contents"><b>Contents</b><ul>{items}</ul></div>'

# ---------------------------------------------------------------- 6. Pages
def build(repo, out):
    os.makedirs(os.path.join(out, "concepts"), exist_ok=True)
    files = sorted(f for f in os.listdir(os.path.join(repo, "concepts")) if f.endswith(".md") and not f.startswith("_"))
    found = {f[:-3]: read_entry(f[:-3], open(os.path.join(repo, "concepts", f), encoding="utf-8").read()) for f in files}
    readme = open(os.path.join(repo, "README.md"), encoding="utf-8").read()
    order = [s for s in re.findall(r"\]\(concepts/([a-z0-9-]+)\.md\)", readme) if s in found]   # reading order = order on the main page
    order += [s for s in sorted(found) if s not in order]
    entries = [found[s] for s in order]
    by_title = sorted(entries, key=lambda en: en["title"].lower())
    index_of = {en["slug"]: i for i, en in enumerate(entries)}
    edges = sorted({tuple(sorted((index_of[en["slug"]], index_of[t]))) for en in entries for t in en["links"] if t in index_of})
    kinds = sorted({en["kind"] for en in entries})

    for en in entries:
        body, tokens = to_html(en["body"])
        body = re.sub(r"<!-- infobox -->\s*<table>\s*<thead>.*?</thead>",
                      f'<table class="infobox"><caption>{html.escape(en["title"])}</caption>', body, flags=re.S)
        body = body.replace("<!-- quiz -->", cards_html(en))
        body = body.replace('<sup id="fnref', '&#8288;<sup id="fnref')             # no line break before a reference number
        box = contents_box(tokens)
        if box:
            body = body.replace("<h2", box + "\n<h2", 1)
        page = shell("../", en["title"], fix_links(body), by_title, f'concepts/{en["slug"]}.md', en["slug"])
        open(os.path.join(out, "concepts", en["slug"] + ".html"), "w", encoding="utf-8").write(page)

    # main page: progress box, then the entry list or the map
    text = re.sub(r"^# .+\n", "", readme, count=1)
    body, _ = to_html(text)
    switch = '<div class="switch" role="group" aria-label="View"><button class="btn on" data-view="list" type="button">List</button><button class="btn" data-view="map" type="button">Map</button></div>'
    main = (f'<div id="pbig" class="pbig"></div>{switch}<div id="view-list">{fix_links(body)}</div>'
            f'<div id="view-map" hidden>{map_svg(entries, edges, map_positions(len(entries), edges), kinds)}</div>')
    open(os.path.join(out, "index.html"), "w", encoding="utf-8").write(shell("", SITE_NAME, main, by_title, "README.md"))

    text = open(os.path.join(repo, "references.md"), encoding="utf-8").read()
    text = re.sub(r"^\[Index\]\([^)]*\)\s*$", "", re.sub(r"^# .+\n", "", text, count=1), flags=re.M)
    body, _ = to_html(text)
    open(os.path.join(out, "references.html"), "w", encoding="utf-8").write(shell("", "References", fix_links(body), by_title, "references.md"))

    study = '<div id="study" class="study"><p>The flashcards need JavaScript.</p></div>'
    open(os.path.join(out, "study.html"), "w", encoding="utf-8").write(shell("", "Flashcards", study, by_title, ""))

    data = {"entries": [{"s": en["slug"], "t": en["title"], "k": en["kind"], "sum": en["lead"], "c": en["cards"]} for en in entries]}
    open(os.path.join(out, "data.js"), "w", encoding="utf-8").write("window.CW = " + json.dumps(data, ensure_ascii=False) + ";\n")
    for name in SITE_FILES:
        shutil.copy(os.path.join(HERE, "site", name), os.path.join(out, name))
    return len(entries), sum(len(en["cards"]) for en in entries), len(edges)

# ---------------------------------------------------------------- 7. Link check
def check(out):
    """Every internal link must point to a built page, and every #anchor to an id on that page."""
    problems, links, pages = [], 0, {}
    for folder, _, names in os.walk(out):
        for n in names:
            if n.endswith(".html"):
                p = os.path.join(folder, n); pages[os.path.normpath(p)] = open(p, encoding="utf-8").read()
    ids = {p: set(re.findall(r'\bid="([^"]+)"', t)) | {"map"} for p, t in pages.items()}
    for p, t in pages.items():
        for href in re.findall(r'href="([^"]+)"', t):
            if href.startswith(("http:", "https:", "mailto:")):
                continue
            links += 1
            path, _, anchor = href.partition("#")
            target = os.path.normpath(os.path.join(os.path.dirname(p), path)) if path else p
            if not os.path.exists(target):
                problems.append(f"{os.path.relpath(p, out)}: missing page {href}")
            elif anchor and target in ids and anchor not in ids[target]:
                problems.append(f"{os.path.relpath(p, out)}: missing anchor {href}")
    return links, problems

if __name__ == "__main__":
    repo_dir, out_dir = sys.argv[1], sys.argv[2]
    n_entries, n_cards, n_edges = build(repo_dir, out_dir)
    links, problems = check(out_dir)
    print(f"entries built: {n_entries} | flashcards: {n_cards} | map links: {n_edges} | internal links checked: {links} | problems: {len(problems)}")
    for line in problems:
        print("  " + line)
    sys.exit(1 if problems else 0)
