/** Initialize Bootstrap-owned tooltips and popovers after the DOM is ready. */
export function initializeOverlays(root = document) {
  const bootstrap = window.bootstrap;
  if (!bootstrap) return;

  root.querySelectorAll('[data-bs-toggle="tooltip"]').forEach((element) => {
    bootstrap.Tooltip.getOrCreateInstance(element, {
      container: "body",
      trigger: element.dataset.bsTrigger || "hover focus",
    });
  });

  root.querySelectorAll('[data-bs-toggle="popover"]').forEach((element) => {
    bootstrap.Popover.getOrCreateInstance(element, {
      container: "body",
      trigger: element.dataset.bsTrigger || "click",
      sanitize: true,
    });
  });
}

if (document.readyState === "loading") {
  document.addEventListener("DOMContentLoaded", () => initializeOverlays(), { once: true });
} else {
  initializeOverlays();
}
