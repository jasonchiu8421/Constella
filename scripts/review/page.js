/* Page helpers for a generated review: section jump, copy dialog and JSON. */
(function () {
  "use strict";
  var $ = function (s) { return document.querySelector(s); };
  var jump = $("#jump");
  if (jump) {
    jump.addEventListener("change", function () {
      var el = document.getElementById(jump.value);
      if (el) el.scrollIntoView();
      jump.selectedIndex = 0;
    });
  }

  var dialog = $("#feedback-dialog");
  var out = $("#feedback-text");
  function openFeedback() {
    if (!out || !window.ConstellaReview) return;
    out.value = window.ConstellaReview.exportText();
    if (dialog && dialog.showModal) {
      try { dialog.showModal(); } catch (e) {}
      out.focus();
      out.select();
    }
    try {
      var p = navigator.clipboard.writeText(out.value);
      if (p && p.catch) p.catch(function () { out.select(); });
    } catch (e) {
      out.select();
    }
  }
  var copy = $("#copy");
  if (copy) copy.addEventListener("click", openFeedback);
  var again = $("#copy-again");
  if (again) again.addEventListener("click", function () {
    if (!out) return;
    out.select();
    try {
      var p = navigator.clipboard.writeText(out.value);
      if (p && p.catch) p.catch(function () {});
    } catch (e) {}
    try { document.execCommand("copy"); } catch (e) {}
  });
  var close = $("#close-dialog");
  if (close) close.addEventListener("click", function () { if (dialog) dialog.close(); });
  var download = $("#download-json");
  if (download) download.addEventListener("click", function () {
    if (!window.ConstellaReview) return;
    var blob = new Blob([window.ConstellaReview.exportJSON()], { type: "application/json" });
    var a = document.createElement("a");
    a.href = URL.createObjectURL(blob);
    a.download = "review-feedback.json";
    a.click();
    URL.revokeObjectURL(a.href);
  });
})();
