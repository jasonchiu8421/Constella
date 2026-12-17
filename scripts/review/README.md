# Review toolkit

A small, self-contained HTML review page for documents that need item-by-item
human judgement. It was built for Constella's Stage 2 and Stage 3 reviews, and
the working Stage 3 review is the best reference:

- Live page: `work/03-high-level-design/comparison.html`
- Working 100-item Stage 2 page: `work/02-requirements-analysis/review-widget.html`
- Working generator: `work/03-high-level-design/scratch/build31.py` (scratch is disposable)

This folder keeps the fixed, reusable parts out of `scratch/` so they survive.

## What it does

- One article per requirement or proposal.
- Three decisions per item: **Approve**, **Amend**, **Reject**. Click the active
  button again to clear it. The whole row turns green, yellow or red.
- A comment box on every item. Select text in the item and press **Quote
  selection** to put the exact phrase in the comment.
- Autosaves to `localStorage` under a stable key. Reloading or returning later
  keeps the decisions and comments.
- **Send for revision** submits only amend/reject rows and their notes, then
  returns those rows to grey for rechecking. **Send final decisions** is enabled
  only when every row is approve or reject; final votes omit comments.
- If `window.hermes.send` is unavailable or refuses the message, the exact
  payload opens in a dialog so it can be pasted into chat and marked as sent.
  Selections are preserved on failure.
- **Copy feedback** and **Download JSON** provide a manual path.

## Build a page

Edit `example.json` (or copy it) and run:

```bash
python3 scripts/review/build_review.py scripts/review/example.json -o scripts/review/example.html
```

The input fields are documented at the top of `build_review.py`. The generated
HTML is standalone: the review kit, page helpers and submission code are inlined.
No server or network access is required.

Open the output directly in a browser, or attach it in chat. For a remote
Hermes gateway, `::preview` may fall back to a file card because the gateway
cannot read the desktop's local files; the file card and a normal browser work.

## Files

| File | Purpose |
|---|---|
| `review-kit.js` | Injects the traffic-light and comment controls into every `[data-review-id]`. Stores state, exports text/JSON. |
| `review-submit.js` | Send-for-revision and send-final logic, including the chat fallback. |
| `page.js` | Section jump, copy dialog and JSON download. |
| `template.html` | Page shell with placeholders. |
| `build_review.py` | JSON to standalone HTML. |
| `example.json` | Small three-item example, plus one fixed constraint. |
| `example.html` | Generated example; test it here first. |
| `examples/stage3-comparison.html` | Snapshot of the current Stage 3 architecture review, including the decisions-only filter, Send for revision and final decisions. Its send targets are demo-only; the live copy remains in `work/03-high-level-design/`. |

## Reusing the widget in your own HTML

Include `review-kit.js`, put `data-review-id="..."` on each item, and add a
`.rv-slot` where the controls should appear:

```html
<html data-review-key="my-doc-v1">
...
<article data-review-id="SR-101">
  <h3>SR-101 · Refusal</h3>
  <p>An agent refuses a request outside its authority.</p>
  <div class="rv-slot"></div>
</article>
<script src="review-kit.js"></script>
```

Then use `window.ConstellaReview.get()`, `.exportText()` or `.exportJSON()`.

## Limits

- `localStorage` is per browser and per file origin. A sandboxed preview may
  block it; the page then works in memory and warns before closing.
- The traffic-light chrome is injected by JavaScript. A page with scripts
  disabled shows the document but no controls.
- Final votes are not cryptographic approval. The agent must still verify the
  submitted IDs against the current document before publishing.
- `window.hermes.send` has a short prompt cap (about 500 characters). This
  toolkit sends a compact JSON payload for the changed rows, not the full
  document. If the payload is too large, use Copy feedback or Download JSON.
