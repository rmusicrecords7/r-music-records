/* Menu button for pages whose header has the full navigation. */
(function () {
  "use strict";
  var toggle = document.querySelector(".mobile-menu-toggle[data-menu]");
  var nav = document.getElementById("primary-nav");
  if (!toggle || !nav) return;
  function set(open) {
    toggle.setAttribute("aria-expanded", String(open));
    toggle.setAttribute("aria-label", open ? toggle.dataset.close : toggle.dataset.open);
    nav.classList.toggle("is-open", open);
  }
  toggle.addEventListener("click", function () { set(toggle.getAttribute("aria-expanded") !== "true"); });
  nav.addEventListener("click", function (event) { if (event.target.closest("a")) set(false); });
  document.addEventListener("keydown", function (event) { if (event.key === "Escape") set(false); });
})();
