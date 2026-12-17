
/* Constella review kit: inject a traffic-light + comment control into every
 * element that carries data-review-id. Self-contained; no dependencies.
 *
 * Usage:
 *   <html data-review-key="constella-architecture-31-v1">
 *   <element data-review-id="SR-101"> ... </element>
 *   include this file with a normal script tag
 *
 * State is stored in localStorage. If storage is unavailable (for example a
 * sandboxed preview), the controls still work in memory and Copy feedback
 * remains available.
 */
(function () {
  "use strict";
  if (window.ConstellaReview) return;

  var STYLE_ID = "constella-review-style";
  if (!document.getElementById(STYLE_ID)) {
    var style = document.createElement("style");
    style.id = STYLE_ID;
    style.textContent = [
      ".rv-widget{margin-top:10px;font:14px/1.45 system-ui,-apple-system,'Segoe UI',Arial,sans-serif}",
      ".rv-bar{display:flex;flex-wrap:wrap;gap:6px;align-items:center}",
      ".rv-btn{display:inline-flex;align-items:center;gap:6px;border:1px solid #cbd6cc;background:#fff;color:#243434;border-radius:6px;padding:6px 9px;font:600 12px/1 inherit;cursor:pointer}",
      ".rv-btn:hover{border-color:#8fa097}",
      ".rv-dot{width:9px;height:9px;border-radius:50%;flex:none}",
      ".rv-approve .rv-dot{background:#22a35a}",
      ".rv-amend .rv-dot{background:#e0a526}",
      ".rv-reject .rv-dot{background:#d64545}",
      ".rv-quote{border-style:dashed;color:#4b6257;font-weight:500}",
      ".rv-btn[aria-pressed='true']{box-shadow:inset 0 0 0 1px currentColor}",
      ".rv-approve[aria-pressed='true']{background:#eef8f0;border-color:#9bcfaa;color:#176232}",
      ".rv-amend[aria-pressed='true']{background:#fff7e5;border-color:#e7c477;color:#7a5200}",
      ".rv-reject[aria-pressed='true']{background:#fdeeee;border-color:#e0a0a0;color:#972525}",
      ".rv-state{margin-left:auto;font-size:12px;color:#6b7b73;white-space:nowrap}",
      ".rv-note{width:100%;margin-top:7px;box-sizing:border-box;border:1px solid #b1bdb7;border-radius:6px;padding:7px 8px;font:inherit;resize:vertical;min-height:38px;background:#fff;color:inherit}",
      ".rv-note:focus{outline:2px solid #14584933;border-color:#145849}",
      ".rv-widget[data-rv-status='approve'] .rv-state{color:#176232}",
      ".rv-widget[data-rv-status='amend'] .rv-state{color:#7a5200}",
      ".rv-widget[data-rv-status='reject'] .rv-state{color:#972525}",
      "[data-review-status='approve']{border-left:4px solid #22a35a}",
      "[data-review-status='amend']{border-left:4px solid #e0a526}",
      "[data-review-status='reject']{border-left:4px solid #d64545}",
      "@media(max-width:680px){.rv-state{margin-left:0;width:100%}}"
    ].join("");
    document.head.appendChild(style);
  }

  var keyAttr = document.documentElement.getAttribute("data-review-key") || "default";
  var storageKey = "constella-review:" + keyAttr;
  var storageOK = true;
  var saved = {};
  try {
    var raw = window.localStorage.getItem(storageKey);
    if (raw) saved = JSON.parse(raw) || {};
  } catch (e) {
    storageOK = false;
  }

  var items = Array.prototype.slice.call(document.querySelectorAll("[data-review-id]"));
  var state = {};
  items.forEach(function (item) {
    var id = item.getAttribute("data-review-id");
    if (saved[id] && typeof saved[id] === "object") {
      state[id] = {
        decision: saved[id].decision || "",
        note: saved[id].note || ""
      };
    }
  });

  function persist() {
    var clean = {};
    Object.keys(state).forEach(function (id) {
      var v = state[id];
      if (v && (v.decision || (v.note && v.note.trim()))) {
        clean[id] = { decision: v.decision || "", note: v.note || "" };
      }
    });
    if (!storageOK) return;
    try {
      window.localStorage.setItem(storageKey, JSON.stringify(clean));
    } catch (e) {
      storageOK = false;
      updateProgress();
    }
  }

  function entry(id) {
    if (!state[id]) state[id] = { decision: "", note: "" };
    return state[id];
  }

  function statusLabel(v) {
    if (!v || (!v.decision && !(v.note && v.note.trim()))) return "Unreviewed";
    if (v.decision === "approve") return "Approved";
    if (v.decision === "amend") return "Needs amendment";
    if (v.decision === "reject") return "Rejected";
    return "Comment";
  }

  function makeWidget(item) {
    var id = item.getAttribute("data-review-id");
    var slot = item.querySelector(".rv-slot") || item;
    var widget = document.createElement("div");
    widget.className = "rv-widget";
    widget.setAttribute("data-rv-for", id);

    var bar = document.createElement("div");
    bar.className = "rv-bar";
    bar.setAttribute("role", "group");
    bar.setAttribute("aria-label", "Review decision for " + id);

    function button(kind, label, title) {
      var b = document.createElement("button");
      b.type = "button";
      b.className = "rv-btn rv-" + kind;
      b.setAttribute("data-rv-action", kind);
      b.setAttribute("aria-pressed", "false");
      b.title = title;
      if (kind !== "quote") {
        var dot = document.createElement("span");
        dot.className = "rv-dot";
        b.appendChild(dot);
      }
      b.appendChild(document.createTextNode(label));
      return b;
    }

    var approve = button("approve", "Approve", "Approve this item");
    var amend = button("amend", "Amend", "Needs amendment");
    var reject = button("reject", "Reject", "Reject this item");
    var quote = button("quote", "Quote selection", "Insert selected text into the comment box");

    var status = document.createElement("span");
    status.className = "rv-state";

    bar.appendChild(approve);
    bar.appendChild(amend);
    bar.appendChild(reject);
    bar.appendChild(quote);
    bar.appendChild(status);

    var note = document.createElement("textarea");
    note.className = "rv-note";
    note.rows = 2;
    note.placeholder = "Add a comment…";
    note.setAttribute("aria-label", "Comment on " + id);

    widget.appendChild(bar);
    widget.appendChild(note);
    slot.appendChild(widget);

    widget._refs = { approve: approve, amend: amend, reject: reject, quote: quote, status: status, note: note };

    [approve, amend, reject].forEach(function (b) {
      b.addEventListener("click", function () {
        var kind = b.getAttribute("data-rv-action");
        var v = entry(id);
        v.decision = v.decision === kind ? "" : kind;
        persist();
        renderItem(id);updateProgress();
        if (v.decision === "amend") note.focus();
      });
    });

    note.addEventListener("input", function () {
      var v = entry(id);
      v.note = note.value;
      persist();
      renderItem(id);updateProgress();
    });

    quote.addEventListener("click", function () {
      var sel = window.getSelection();
      var text = sel && !sel.isCollapsed ? String(sel).trim() : "";
      if (!text) {
        status.textContent = "Select text first";
        return;
      }
      var anchor = sel.anchorNode;
      if (!anchor || !item.contains(anchor) || (anchor.nodeType === 1 ? anchor : anchor.parentElement).closest(".rv-widget")) {
        status.textContent = "Select text in this item";
        return;
      }
      text = text.replace(/\s+/g, " ").slice(0, 300);
      var prefix = '> "' + text + '"\n';
      var v = entry(id);
      v.note = prefix + (v.note && v.note.indexOf(prefix) !== 0 ? v.note : "");
      note.value = v.note;
      persist();
      renderItem(id);updateProgress();
      note.focus();
      if (sel && sel.removeAllRanges) sel.removeAllRanges();
    });

    return widget;
  }

  var widgets = {};
  items.forEach(function (item) {
    widgets[item.getAttribute("data-review-id")] = makeWidget(item);
  });

  function renderItem(id) {
    var item = document.querySelector('[data-review-id="' + id.replace(/"/g, '\\"') + '"]');
    var widget = widgets[id];
    if (!item || !widget) return;
    var v = state[id] || { decision: "", note: "" };
    item.setAttribute("data-review-status", v.decision || "");
    widget.setAttribute("data-rv-status", v.decision || "");
    widget._refs.approve.setAttribute("aria-pressed", v.decision === "approve" ? "true" : "false");
    widget._refs.amend.setAttribute("aria-pressed", v.decision === "amend" ? "true" : "false");
    widget._refs.reject.setAttribute("aria-pressed", v.decision === "reject" ? "true" : "false");
    widget._refs.status.textContent = storageOK ? statusLabel(v) : "Storage unavailable — copy before closing";
    if (widget._refs.note.value !== v.note) widget._refs.note.value = v.note || "";
  }

  function updateProgress() {
    var decided = 0;
    var comments = 0;
    items.forEach(function (item) {
      var v = state[item.getAttribute("data-review-id")];
      if (v && v.decision) decided++;
      if (v && v.note && v.note.trim()) comments++;
    });
    var el = document.getElementById("rv-progress");
    if (el) el.textContent = decided + "/" + items.length + " decided" + (comments ? " · " + comments + " comment" + (comments === 1 ? "" : "s") : "");
    var msg = document.getElementById("rv-msg");
    if (msg && !storageOK) msg.textContent = "Storage unavailable. Copy your feedback before closing this page.";
  }

  function renderAll() {
    items.forEach(function (item) {
      renderItem(item.getAttribute("data-review-id"));
    });
    updateProgress();
  }

  function cleanState() {
    var out = {};
    Object.keys(state).forEach(function (id) {
      var v = state[id];
      if (v && (v.decision || (v.note && v.note.trim()))) {
        out[id] = { decision: v.decision || "", note: v.note || "" };
      }
    });
    return out;
  }

  function exportText() {
    var lines = ["Constella review feedback — unmarked items remain undecided."];
    items.forEach(function (item) {
      var id = item.getAttribute("data-review-id");
      var v = state[id];
      if (!v || (!v.decision && !(v.note && v.note.trim()))) return;
      var label = { approve: "Approve", amend: "Amend", reject: "Reject" }[v.decision] || "";
      var note = (v.note || "").trim().replace(/\n/g, " ");
      lines.push(id + ": " + [label, note].filter(Boolean).join(" — "));
    });
    return lines.join("\n");
  }

  function exportJSON() {
    return JSON.stringify({
      review_key: keyAttr,
      exported_at: new Date().toISOString(),
      total: items.length,
      items: cleanState()
    }, null, 2);
  }

  window.ConstellaReview = {
    get: cleanState,
    exportText: exportText,
    exportJSON: exportJSON,
    key: storageKey,
    clear: function () {
      state = {};
      var savedClean = {};
      if (storageOK) {
        try { window.localStorage.removeItem(storageKey); } catch (e) {}
      }
      renderAll();
    }
  };

  renderAll();
  window.dispatchEvent(new CustomEvent("constella-review-ready", { detail: { total: items.length } }));
})();

