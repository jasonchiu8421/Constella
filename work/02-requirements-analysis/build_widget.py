#!/usr/bin/env python3
"""Build the simple Constella review page from the approved specification.

The page is deliberately plain: one article per requirement, a small injected
traffic-light + comment widget, localStorage autosave, and a Copy feedback
dialog. The widget itself lives in review-kit.js and is inlined so the output
is a single portable HTML file.
"""
from __future__ import annotations

import hashlib
import html
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SPEC_PATH = ROOT / "mvp-specification.md"
KIT_PATH = ROOT / "review-kit.js"
OUT_PATH = ROOT / "review-widget.html"

REQ = re.compile(
    r"^- \*\*(SR-\d+|NFR-\d+)\s+([^.*]+?)\.\*\*\s+(.+?)\s+\*\((.+?)\)\*$",
    re.MULTILINE,
)


def parse_requirements(text: str) -> list[tuple[str, list[dict[str, str]]]]:
    sections: list[tuple[str, list[dict[str, str]]]] = []
    current: tuple[str, list[dict[str, str]]] | None = None
    for line in text.splitlines():
        if line.startswith("### "):
            current = (line[4:].strip(), [])
            sections.append(current)
            continue
        m = REQ.match(line)
        if m and current is not None:
            rid, title, body, source = m.groups()
            current[1].append(
                {"id": rid, "title": title.strip(), "body": body.strip(), "source": source.strip()}
            )
    return [(title, items) for title, items in sections if items]


def main() -> None:
    src = SPEC_PATH.read_text(encoding="utf-8")
    sections = parse_requirements(src)
    total = sum(len(items) for _, items in sections)
    key = "constella-mvp-" + hashlib.sha256(src.encode("utf-8")).hexdigest()[:12]

    parts: list[str] = []
    options: list[str] = []
    for idx, (title, items) in enumerate(sections, 1):
        slug = f"sec-{idx}"
        options.append(f'<option value="{slug}">{html.escape(title)}</option>')
        parts.append(f'<h2 id="{slug}">{html.escape(title)}</h2>')
        for r in items:
            rid = html.escape(r["id"])
            title_html = html.escape(r["title"])
            body_html = html.escape(r["body"])
            source_html = html.escape(r["source"])
            parts.append(
                f'<article class="item" id="{rid}" data-review-id="{rid}">'
                f'<div class="item-body">'
                f'<h3><small>{rid}</small> {title_html}.</h3>'
                f'<p>{body_html}</p>'
                f'<p class="src">{source_html}</p>'
                f"</div>"
                f'<div class="rv-slot"></div>'
                f"</article>"
            )

    kit = KIT_PATH.read_text(encoding="utf-8")
    page = f"""<!doctype html>
<html lang="en" data-review-key="{key}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Constella · MVP review</title>
<style>
*{{box-sizing:border-box}}
body{{margin:0;color:#243434;background:#fffefa;font:15px/1.55 'Segoe UI',Arial,sans-serif}}
header{{position:sticky;top:0;z-index:5;background:#f1f5ef;border-bottom:1px solid #cbd6cc}}
nav,main{{max-width:1040px;margin:auto;padding:0 4%}}
nav{{display:flex;align-items:center;gap:10px;padding-block:9px;flex-wrap:wrap}}
nav h1{{font:600 15px/1.2 'Segoe UI',Arial,sans-serif;margin:0 8px 0 0;white-space:nowrap}}
select,button,textarea{{font:inherit;border:1px solid #b1bdb7;border-radius:6px;padding:7px 9px;background:#fff;color:inherit;min-width:0}}
select{{max-width:34%}}
button{{cursor:pointer}}
#copy{{background:#145849;color:#fff;border:0;padding:8px 12px;margin-left:auto}}
output{{font:600 13px/1.2 ui-monospace,Consolas,monospace;color:#246154;white-space:nowrap}}
#rv-msg{{font-size:12px;color:#8a4a00}}
main{{padding-bottom:90px}}
.intro{{padding:18px 0 6px}}
.intro p{{margin:4px 0;color:#4b5c55}}
h2{{font:normal 24px/1.2 Georgia,serif;color:#155549;margin:30px 0 4px;scroll-margin-top:76px}}
article.item{{display:grid;grid-template-columns:minmax(0,1.6fr) minmax(250px,.9fr);gap:26px;border-top:1px solid #d5dad4;padding:17px 0;scroll-margin-top:70px}}
h3{{margin:3px 0 5px;font-size:16px;line-height:1.35}}
h3 small{{color:#246154;font:600 13px/1 ui-monospace,Consolas,monospace;margin-right:7px}}
article p{{margin:4px 0}}
.src{{font-size:12px;color:#6b7b73}}
dialog{{border:0;border-radius:10px;width:min(92%,620px);padding:16px}}
dialog::backdrop{{background:#112e2c77}}
dialog h3{{margin:0 0 8px;font-size:16px}}
dialog textarea{{width:100%;height:260px;font:13px/1.45 ui-monospace,Consolas,monospace}}
.dialog-actions{{display:flex;gap:8px;justify-content:flex-end;margin-top:10px}}
.dialog-actions button{{background:#145849;color:#fff;border:0}}
.dialog-actions button.ghost{{background:#e7ede8;color:#243434}}
@media(max-width:720px){{
  article.item{{grid-template-columns:1fr;gap:2px}}
  select{{max-width:100%}}
  #copy{{margin-left:0}}
}}
</style>
</head>
<body>
<header>
<nav>
<h1>Constella · MVP review</h1>
<select id="jump" aria-label="Jump to section"><option value="">Sections…</option>{''.join(options)}</select>
<output id="rv-progress">0/{total} decided</output>
<span id="rv-msg"></span>
<button id="copy">Copy feedback</button>
</nav>
</header>
<main>
<div class="intro">
<p>Each requirement has three buttons: <b>Approve</b>, <b>Amend</b> (needs a change) or <b>Reject</b> (should not be included). Write a comment whenever it helps. Leave anything you have not decided blank.</p>
<p>Click a button to record the decision; click it again to clear it. Select a phrase in a requirement and press <b>Quote selection</b> to put it in the comment box.</p>
</div>
{''.join(parts)}
</main>
<dialog id="feedback-dialog">
<h3>Review feedback</h3>
<textarea id="feedback-text" readonly aria-label="Review feedback"></textarea>
<div class="dialog-actions">
<button type="button" class="ghost" id="download-json">Download JSON</button>
<button type="button" class="ghost" id="close-dialog">Close</button>
<button type="button" id="copy-again">Copy</button>
</div>
</dialog>
<script>
{kit}
</script>
<script>
(function(){{
  var jump = document.getElementById('jump');
  jump.addEventListener('change', function(){{
    var el = document.getElementById(jump.value);
    if (el) el.scrollIntoView();
    jump.selectedIndex = 0;
  }});
  var dialog = document.getElementById('feedback-dialog');
  var out = document.getElementById('feedback-text');
  function openFeedback(){{
    out.value = window.ConstellaReview.exportText();
    dialog.showModal();
    out.focus();
    out.select();
    try {{
      var p = navigator.clipboard.writeText(out.value);
      if (p && p.catch) p.catch(function () {{ out.select(); }});
    }} catch (e) {{}}
  }}
  document.getElementById('copy').addEventListener('click', openFeedback);
  document.getElementById('close-dialog').addEventListener('click', function(){{ dialog.close(); }});
  document.getElementById('copy-again').addEventListener('click', function(){{
    out.select();
    try {{ navigator.clipboard.writeText(out.value); }} catch (e) {{}}
    try {{ document.execCommand('copy'); }} catch (e) {{}}
  }});
  document.getElementById('download-json').addEventListener('click', function(){{
    var blob = new Blob([window.ConstellaReview.exportJSON()], {{type:'application/json'}});
    var a = document.createElement('a');
    a.href = URL.createObjectURL(blob);
    a.download = 'review-feedback.json';
    a.click();
    URL.revokeObjectURL(a.href);
  }});
}})();
</script>
</body>
</html>
"""
    OUT_PATH.write_text(page, encoding="utf-8")
    print(f"Wrote {OUT_PATH} ({len(page):,} bytes), {total} requirements in {len(sections)} sections, key {key}")


if __name__ == "__main__":
    main()
