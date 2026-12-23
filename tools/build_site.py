"""Build the CoLearning Wiki website from the Markdown files of this repository.

Usage:   python tools/build_site.py REPO_DIR OUT_DIR
Needs:   pip install markdown

Sections
  1. Settings        every name, address and colour used below
  2. Markdown        turning one Markdown file into HTML
  3. Page shell      header, sidebar, tabs and footer around the HTML
  4. Pages           entries, main page, references page, search index
  5. Link check      every internal link must point to a page that was built
"""
import datetime, html, json, os, re, sys
import markdown

# ---------------------------------------------------------------- 1. Settings
SITE_NAME = "CoLearning Wiki"
REPO_URL = "https://github.com/MariosTsatsos/CoLearning-Wiki"
BRANCH = "main"
MARKDOWN_EXTENSIONS = ["tables", "footnotes", "toc", "sane_lists"]
MIN_HEADINGS_FOR_CONTENTS = 3      # a contents box appears from this many sections
SEARCH_SUMMARY_CHARS = 220         # length of the text kept per entry for the search box

CSS = """
:root{--line:#a2a9b1;--soft:#f8f9fa;--link:#1a56b0;--text:#202122;--muted:#54595d}
*{box-sizing:border-box}
body{margin:0;font:15px/1.6 -apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,Helvetica,Arial,sans-serif;color:var(--text);background:#f6f6f6}
a{color:var(--link);text-decoration:none}a:hover{text-decoration:underline}
header.top{display:flex;align-items:center;gap:24px;padding:10px 20px;background:#fff;border-bottom:1px solid var(--line)}
.brand{display:flex;align-items:center;gap:10px;color:var(--text)}.brand:hover{text-decoration:none}
.mark{display:inline-flex;align-items:center;justify-content:center;width:38px;height:38px;border:2px solid var(--text);border-radius:50%;font:700 14px Georgia,serif}
.name{font:22px "Linux Libertine",Georgia,"Times New Roman",serif}
.search{position:relative;flex:1;max-width:460px}
.search input{width:100%;padding:7px 10px;border:1px solid var(--line);border-radius:2px;font-size:14px}
#hits{position:absolute;left:0;right:0;top:100%;margin:0;padding:0;list-style:none;background:#fff;border:1px solid var(--line);border-top:0;display:none;z-index:5}
#hits li a{display:block;padding:6px 10px;color:var(--text)}#hits li a:hover{background:#eaf3ff;text-decoration:none}
#hits small{display:block;color:var(--muted)}
.frame{display:flex;max-width:1200px;margin:0 auto}
nav.side{width:190px;flex:none;padding:18px 14px;font-size:13px}
nav.side h3{margin:14px 0 4px;padding-bottom:2px;border-bottom:1px solid #c8ccd1;font-size:12px;font-weight:400;color:var(--muted)}
nav.side ul{margin:0;padding:0;list-style:none}nav.side li{padding:2px 0}
main{flex:1;min-width:0;margin:14px 14px 30px 0;padding:18px 28px 30px;background:#fff;border:1px solid var(--line)}
.tabs{float:right;font-size:13px}.tabs a,.tabs span{margin-left:14px}.tabs span{font-weight:600}
h1.title{margin:0;font:400 30px/1.3 "Linux Libertine",Georgia,"Times New Roman",serif;border-bottom:1px solid var(--line)}
.sub{font-size:13px;color:var(--muted);margin:2px 0 14px}
main h2{margin:26px 0 8px;font:400 23px/1.3 "Linux Libertine",Georgia,"Times New Roman",serif;border-bottom:1px solid var(--line)}
main h3{font-size:17px;margin:18px 0 6px}
table{border-collapse:collapse;margin:12px 0}th,td{border:1px solid var(--line);padding:6px 9px;vertical-align:top;text-align:left}th{background:#eaecf0}
table.infobox{float:right;clear:right;width:290px;margin:4px 0 14px 22px;background:var(--soft);font-size:13.5px}
table.infobox caption{padding:6px;font-weight:700;background:#dfe7f5;border:1px solid var(--line);border-bottom:0}
table.infobox td:first-child{width:38%;background:#eef1f5}
.contents{display:inline-block;margin:10px 0;padding:8px 16px 8px 10px;background:var(--soft);border:1px solid var(--line);font-size:14px}
.contents b{display:block;text-align:center}.contents ul{margin:4px 0;padding-left:18px;list-style:decimal}
code{background:#f1f2f4;padding:1px 4px;border-radius:2px;font-size:13.5px}
sup a.footnote-ref::before{content:"["}sup a.footnote-ref::after{content:"]"}sup{line-height:0;font-size:11.5px}
.footnote hr{display:none}.footnote ol{font-size:13.5px;padding-left:28px}.footnote p{margin:2px 0}
li:target,sup:target{background:#eaf3ff}
footer{max-width:1200px;margin:0 auto;padding:0 20px 30px 204px;font-size:12.5px;color:var(--muted)}
@media (max-width:820px){.frame{display:block}nav.side{width:auto;padding:8px 14px}nav.side ul{display:flex;flex-wrap:wrap;gap:2px 14px}
 main{margin:0;padding:14px 16px;border-left:0;border-right:0}table.infobox{float:none;width:100%;margin:10px 0}footer{padding:12px 16px}.tabs{float:none;margin-bottom:6px}.tabs a:first-child,.tabs span:first-child{margin-left:0}}
"""

SEARCH_JS = """
(function(){var root=document.body.getAttribute('data-root'),q=document.getElementById('q'),hits=document.getElementById('hits'),data=null;
function show(){var s=q.value.trim().toLowerCase();hits.innerHTML='';if(!s||!data){hits.style.display='none';return}
 var found=data.filter(function(e){return (e.t+' '+e.s).toLowerCase().indexOf(s)>=0}).slice(0,8);
 found.forEach(function(e){var li=document.createElement('li'),a=document.createElement('a'),sm=document.createElement('small');
  a.href=root+e.u;a.textContent=e.t;sm.textContent=e.s;a.appendChild(sm);li.appendChild(a);hits.appendChild(li)});
 hits.style.display=found.length?'block':'none'}
q.addEventListener('input',show);q.addEventListener('focus',function(){if(data){show();return}
 fetch(root+'search.json').then(function(r){return r.json()}).then(function(d){data=d;show()})});
document.addEventListener('click',function(ev){if(!ev.target.closest('.search'))hits.style.display='none'})})();
"""

# ---------------------------------------------------------------- 2. Markdown
def to_html(text):
    """Markdown to HTML. Returns the HTML and the list of section headings."""
    md = markdown.Markdown(extensions=MARKDOWN_EXTENSIONS)
    return md.convert(text), md.toc_tokens

def fix_links(page_html):
    """Links between Markdown files become links between built pages."""
    page_html = re.sub(r'href="(\.\./)?README\.md(#[^"]*)?"', lambda m: f'href="{m.group(1) or ""}index.html{m.group(2) or ""}"', page_html)
    return re.sub(r'href="(?!https?:)([^"#]+)\.md(#[^"]*)?"', lambda m: f'href="{m.group(1)}.html{m.group(2) or ""}"', page_html)

def plain(text):
    """Markdown paragraph to plain text, for the search box."""
    text = re.sub(r"\[\^[^\]]+\]", "", text)
    text = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", text)
    return re.sub(r"[*`]", "", text).strip()

# ---------------------------------------------------------------- 3. Page shell
def shell(root, title, body, entries, source_path):
    """Wraps page content in the header, sidebar, tabs and footer. root is '' or '../'."""
    e = html.escape
    side = "".join(f'<li><a href="{root}concepts/{s}.html">{e(t)}</a></li>' for s, t in entries)
    tabs = (f'<div class="tabs"><span>Article</span><a href="{REPO_URL}/edit/{BRANCH}/{source_path}">Edit</a>'
            f'<a href="{REPO_URL}/commits/{BRANCH}/{source_path}">History</a></div>')
    built = datetime.date.today().isoformat()
    return f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title) if title == SITE_NAME else e(title) + ' - ' + SITE_NAME}</title><link rel="stylesheet" href="{root}style.css"></head>
<body data-root="{root}">
<header class="top"><a class="brand" href="{root}index.html"><span class="mark">CW</span><span class="name">{SITE_NAME}</span></a>
<div class="search"><input id="q" type="search" placeholder="Search the wiki" autocomplete="off" aria-label="Search the wiki"><ul id="hits"></ul></div></header>
<div class="frame"><nav class="side">
<h3>Navigation</h3><ul><li><a href="{root}index.html">Main page</a></li><li><a href="{root}references.html">References</a></li></ul>
<h3>Entries</h3><ul>{side}</ul>
<h3>Contribute</h3><ul><li><a href="{REPO_URL}">Repository on GitHub</a></li><li><a href="{REPO_URL}/new/{BRANCH}/concepts">Add an entry</a></li></ul>
</nav>
<main>{tabs}<h1 class="title">{e(title)}</h1><div class="sub">From the {SITE_NAME}</div>
{body}
</main></div>
<footer>Built on {built} from the <a href="{REPO_URL}">CoLearning-Wiki repository</a>. Statements are cited to their sources. Sections marked "Added by Claude" are additions.</footer>
<script src="{root}search.js"></script></body></html>
"""

def contents_box(tokens):
    if len(tokens) < MIN_HEADINGS_FOR_CONTENTS:
        return ""
    items = "".join(f'<li><a href="#{t["id"]}">{html.escape(t["name"])}</a></li>' for t in tokens)
    return f'<div class="contents"><b>Contents</b><ul>{items}</ul></div>'

# ---------------------------------------------------------------- 4. Pages
def build(repo, out):
    os.makedirs(os.path.join(out, "concepts"), exist_ok=True)
    files = sorted(f for f in os.listdir(os.path.join(repo, "concepts")) if f.endswith(".md") and not f.startswith("_"))
    raw = {f[:-3]: open(os.path.join(repo, "concepts", f), encoding="utf-8").read() for f in files}
    title_of = {s: re.search(r"^# (.+)$", t, flags=re.M).group(1).strip() for s, t in raw.items()}
    entries = sorted(title_of.items(), key=lambda kv: kv[1].lower())
    search = []

    for slug, text in raw.items():
        title = title_of[slug]
        text = re.sub(r"^# .+\n", "", text, count=1)                       # title goes into the shell
        text = re.sub(r"^\[Main page\]\([^)]*\) \| \[References\]\([^)]*\)\s*$", "", text, flags=re.M)
        if "## Sources" in text and "[^" in text:                         # numbered references sit above the source list
            text = text.replace("## Sources", "## References\n\n///Footnotes Go Here///\n\n## Sources", 1)
        body, tokens = to_html(text)
        body = re.sub(r"<!-- infobox -->\s*<table>\s*<thead>.*?</thead>",
                      f'<table class="infobox"><caption>{html.escape(title)}</caption>', body, flags=re.S)
        body = body.replace('<sup id="fnref', '&#8288;<sup id="fnref')   # no line break before a reference number
        box = contents_box(tokens)
        if box:
            body = body.replace("<h2", box + "\n<h2", 1)
        lead = next((p for p in text.split("\n\n") if p.strip() and not p.lstrip().startswith(("<!--", "|", "#", "["))), "")
        search.append({"t": title, "u": f"concepts/{slug}.html", "s": plain(lead)[:SEARCH_SUMMARY_CHARS]})
        page = shell("../", title, fix_links(body), entries, f"concepts/{slug}.md")
        open(os.path.join(out, "concepts", slug + ".html"), "w", encoding="utf-8").write(page)

    for name, source, title in [("index", "README.md", SITE_NAME), ("references", "references.md", "References")]:
        text = open(os.path.join(repo, source), encoding="utf-8").read()
        text = re.sub(r"^# .+\n", "", text, count=1)
        text = re.sub(r"^\[Index\]\([^)]*\)\s*$", "", text, flags=re.M)
        body, _ = to_html(text)
        open(os.path.join(out, name + ".html"), "w", encoding="utf-8").write(shell("", title, fix_links(body), entries, source))

    open(os.path.join(out, "style.css"), "w", encoding="utf-8").write(CSS)
    open(os.path.join(out, "search.js"), "w", encoding="utf-8").write(SEARCH_JS)
    json.dump(search, open(os.path.join(out, "search.json"), "w", encoding="utf-8"), ensure_ascii=False)
    return len(raw)

# ---------------------------------------------------------------- 5. Link check
def check(out):
    """Every internal link must point to a built page, and every #anchor to an id on that page."""
    problems, links = [], 0
    pages = {}
    for folder, _, names in os.walk(out):
        for n in names:
            if n.endswith(".html"):
                p = os.path.join(folder, n); pages[os.path.normpath(p)] = open(p, encoding="utf-8").read()
    ids = {p: set(re.findall(r'\bid="([^"]+)"', t)) for p, t in pages.items()}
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
    count = build(repo_dir, out_dir)
    links, problems = check(out_dir)
    print(f"entries built: {count} | internal links checked: {links} | problems: {len(problems)}")
    for line in problems:
        print("  " + line)
    sys.exit(1 if problems else 0)
