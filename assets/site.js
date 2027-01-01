// Unity / Godot tabs on code samples. The choice applies to every sample on
// the page and is remembered. Without JavaScript both engines are shown.
(function () {
  "use strict";
  var KEY = "guild.engine";
  function choose(engine) {
    document.querySelectorAll("[data-engine-panel]").forEach(function (p) { p.hidden = p.getAttribute("data-engine-panel") !== engine; });
    document.querySelectorAll("[data-engine-tab]").forEach(function (b) { b.setAttribute("aria-selected", String(b.getAttribute("data-engine-tab") === engine)); });
    try { localStorage.setItem(KEY, engine); } catch (e) { /* private mode */ }
  }
  var tabs = document.querySelectorAll("[data-engine-tab]");
  if (!tabs.length) return;
  tabs.forEach(function (b) {
    b.hidden = false;
    b.addEventListener("click", function () { choose(b.getAttribute("data-engine-tab")); });
  });
  var saved = null;
  try { saved = localStorage.getItem(KEY); } catch (e) { /* private mode */ }
  choose(saved === "godot" ? "godot" : "unity");
})();
