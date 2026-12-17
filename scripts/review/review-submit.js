/* Generic review submission for the Constella review kit.
 *
 * Add #send, #final, #reset and #rv-msg to the page, then set
 * window.ReviewConfig before loading this file:
 *
 *   window.ReviewConfig = {
 *     target: "work/03-high-level-design/comparison.html",
 *     revisionInstruction: "Revise only these rows...",
 *     finalInstruction: "Record these final decisions...",
 *     revisionReceipt: "Revision requested.",
 *     finalReceipt: "Final decisions sent."
 *   };
 *
 * If window.hermes.send is unavailable or refuses the handoff, the exact
 * payload is shown in #feedback-dialog so it can be pasted into chat and
 * marked as sent. Selections are not cleared on failure.
 */
(function () {
  "use strict";
  var cfg = Object.assign({
    target: "",
    revisionInstruction: "Revise only the submitted rows. Preserve comments and unaffected votes.",
    finalInstruction: "Record these final decisions. Do not revise.",
    revisionReceipt: "Revision requested.",
    finalReceipt: "Final decisions sent.",
    revisionLabel: "Send for revision",
    finalLabel: "Send final decisions"
  }, window.ReviewConfig || {});

  var $ = function (s) { return document.querySelector(s); };
  var send = $("#send");
  var final = $("#final");
  var reset = $("#reset");
  var msg = $("#rv-msg");
  var dialog = $("#feedback-dialog");
  if (!send && !final) return;

  var rows = Array.prototype.slice.call(document.querySelectorAll("article[data-review-id]"));
  var busy = false;
  var lastFinal = "";

  function entries() { return Object.entries(window.ConstellaReview.get()); }
  function changes() { return entries().filter(function (e) { return ["amend", "reject"].indexOf(e[1].decision) !== -1; }); }
  function decisions() {
    var out = {};
    entries().forEach(function (e) { out[e[0]] = e[1].decision; });
    return out;
  }

  function update() {
    var n = changes().length;
    var votes = decisions();
    if (send) {
      send.textContent = cfg.revisionLabel + " (" + n + ")";
      send.disabled = busy || !n;
    }
    if (final) {
      final.textContent = cfg.finalLabel;
      final.disabled = busy || rows.some(function (r) {
        return ["approve", "reject"].indexOf(votes[r.getAttribute("data-review-id")]) === -1;
      }) || lastFinal === JSON.stringify(votes);
    }
    if (reset) reset.disabled = busy;
  }

  function finishSubmission(isFinal, data) {
    if (isFinal) {
      lastFinal = JSON.stringify(data);
    } else {
      // Yellow/red rows go back to grey for rechecking; their notes stay.
      rows.forEach(function (row) {
        var v = data[row.getAttribute("data-review-id")];
        if (!v) return;
        var button = row.querySelector('[data-rv-action="' + v.decision + '"]');
        if (button) button.click();
      });
    }
    if (msg) msg.textContent = isFinal ? cfg.finalReceipt : cfg.revisionReceipt;
    update();
  }

  async function submit(isFinal) {
    if (busy) return;
    if (!isFinal) {
      var missing = changes().find(function (e) { return e[1].decision === "amend" && !e[1].note.trim(); });
      if (missing) {
        if (msg) msg.textContent = "Add a note for " + missing[0];
        var note = document.querySelector('[data-review-id="' + missing[0] + '"] .rv-note');
        if (note) note.focus();
        return;
      }
    }
    var data = isFinal ? decisions() : Object.fromEntries(changes());
    var text = (isFinal ? cfg.finalInstruction : cfg.revisionInstruction) +
      (cfg.target ? " Target: " + cfg.target + "." : "") +
      " " + JSON.stringify(data);

    busy = true;
    update();
    var main = $("main");
    if (main) main.inert = true;
    try {
      var result;
      if (typeof window.hermes?.send === "function") {
        result = await window.hermes.send(text);
      }
      if (typeof window.hermes?.send !== "function" || result === false ||
          result?.ok === false || result?.success === false || result?.error) {
        throw new Error("send unavailable");
      }
      finishSubmission(isFinal, data);
    } catch (e) {
      if (msg) msg.textContent = "Not sent. Paste in chat, then mark as sent.";
      var out = $("#feedback-text");
      if (out) out.value = text;
      if (dialog && dialog.showModal) {
        try { dialog.showModal(); } catch (e2) {}
        if (out) { out.focus(); out.select(); }
      }
      var manual = $("#manual");
      if (manual) {
        manual.hidden = false;
        manual.onclick = function () {
          if (dialog) dialog.close();
          finishSubmission(isFinal, data);
        };
      }
    } finally {
      busy = false;
      if (main) main.inert = false;
      update();
    }
  }

  if (send) send.addEventListener("click", function () { submit(false); });
  if (final) final.addEventListener("click", function () { submit(true); });
  if (reset) reset.addEventListener("click", function () {
    window.ConstellaReview.clear();
    lastFinal = "";
    if (msg) msg.textContent = "";
    update();
  });
  document.addEventListener("click", function (e) {
    if (e.target.closest("article button,#reset")) {
      lastFinal = "";
      update();
    }
  });
  update();
})();
