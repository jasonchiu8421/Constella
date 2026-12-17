#!/usr/bin/env python3
"""Build a standalone review page from a small JSON description.

Usage:
    python3 scripts/review/build_review.py input.json -o output.html

The input schema is deliberately small:
{
  "title": "Review title",
  "key": "stable-storage-key",
  "intro_title": "Optional heading",
  "intro": ["Paragraph", "Paragraph"],
  "sources": "Optional HTML for a collapsible sources note",
  "target": "path/to/document/to/revise",
  "sections": [
    {"title": "Section name", "items": [
      {"id": "C01", "tag": "RETAIN", "title": "Short title",
       "body": "What is proposed", "body_label": "Proposed",
       "why": "Optional reason", "refs": "SR-101 · SR-102"},
      {"id": "C02", "tag": "REMOVE", "title": "Settled constraint",
       "body": "Constraint text", "body_label": "MVP constraint", "fixed": true}
    ]}
  ]
}
"""
from __future__ import annotations

import argparse
import hashlib
import html
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
TEMPLATE = (ROOT / "template.html").read_text(encoding="utf-8")
KIT = (ROOT / "review-kit.js").read_text(encoding="utf-8")
PAGE = (ROOT / "page.js").read_text(encoding="utf-8")
SUBMIT = (ROOT / "review-submit.js").read_text(encoding="utf-8")


def esc(value: object) -> str:
    return html.escape(str(value or ""))


def item_html(item: dict) -> str:
    rid = esc(item.get("id", ""))
    tag = esc(item.get("tag", ""))
    title = esc(item.get("title", ""))
    label = esc(item.get("body_label", "Proposed"))
    body = esc(item.get("body", ""))
    why = esc(item.get("why", ""))
    refs = esc(item.get("refs", ""))
    head = f'<h3><small>{rid}{" · " + tag if tag else ""}</small> {title}</h3>'
    parts = [head, f"<p><b>{label}:</b> {body}</p>"]
    if why:
        parts.append(f"<p><b>Why:</b> {why}</p>")
    if refs:
        parts.append(f'<p class="src">{refs}</p>')
    body_html = "".join(parts)
    if item.get("fixed"):
        return f'<article class="fixed"><div class="item-body">{body_html}</div></article>'
    return (
        f'<article class="item" data-review-id="{rid}">'
        f'<div class="item-body">{body_html}</div>'
        f'<div class="rv-slot"></div>'
        f"</article>"
    )


def build(data: dict) -> tuple[str, int]:
    sections = data.get("sections") or []
    total = sum(1 for s in sections for i in (s.get("items") or []) if not i.get("fixed"))
    key = str(data.get("key") or ("review-" + hashlib.sha256(json.dumps(data, sort_keys=True).encode()).hexdigest()[:12]))

    options: list[str] = []
    body: list[str] = []
    for idx, section in enumerate(sections, 1):
        slug = f"area{idx}"
        options.append(f'<option value="{slug}">{esc(section.get("title", ""))}</option>')
        body.append(f'<h2 id="{slug}">{esc(section.get("title", ""))}</h2>')
        for item in section.get("items") or []:
            body.append(item_html(item))

    intro: list[str] = []
    if data.get("intro_title"):
        intro.append(f'<h2>{esc(data["intro_title"])}</h2>')
    if data.get("intro_html"):
        intro.append(str(data["intro_html"]))
    else:
        for paragraph in data.get("intro") or []:
            intro.append(f"<p>{esc(paragraph)}</p>")
    if data.get("sources"):
        intro.append("<details><summary>Sources and limits</summary>" + str(data["sources"]) + "</details>")
    intro_html = '<section class="intro">' + "".join(intro) + "</section>" if intro else ""

    config = {
        "target": data.get("target", ""),
        "revisionInstruction": data.get(
            "revision_instruction",
            "Revise only the submitted rows. Preserve comments and unaffected votes.",
        ),
        "finalInstruction": data.get(
            "final_instruction",
            "Record these final decisions. Do not revise.",
        ),
        "revisionReceipt": data.get("revision_receipt", "Revision requested."),
        "finalReceipt": data.get("final_receipt", "Final decisions sent."),
        "revisionLabel": data.get("revision_label", "Send for revision"),
        "finalLabel": data.get("final_label", "Send final decisions"),
    }

    page = (
        TEMPLATE.replace("{{KEY}}", esc(key))
        .replace("{{TITLE}}", esc(data.get("title", "Review")))
        .replace("{{OPTIONS}}", "".join(options))
        .replace("{{TOTAL}}", str(total))
        .replace("{{INTRO}}", intro_html)
        .replace("{{ITEMS}}", "".join(body))
        .replace("{{KIT}}", KIT)
        .replace("{{PAGE}}", PAGE)
        .replace("{{SUBMIT}}", SUBMIT)
        .replace("{{CONFIG}}", json.dumps(config, indent=2))
    )
    return page, total


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("input", type=Path)
    parser.add_argument("-o", "--output", type=Path, required=True)
    args = parser.parse_args()
    data = json.loads(args.input.read_text(encoding="utf-8"))
    page, total = build(data)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(page, encoding="utf-8")
    print(f"Wrote {args.output} ({len(page):,} bytes), {total} votable items")


if __name__ == "__main__":
    main()
