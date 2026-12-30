function initializeContextPanel() {
  const panel = document.querySelector("[data-context-panel]");
  if (!panel) return;

  let lastTrigger = null;

  function closePanel() {
    panel.classList.remove("is-open");
    lastTrigger?.setAttribute("aria-expanded", "false");
    lastTrigger?.focus();
  }

  document.addEventListener("click", (event) => {
    const openTrigger = event.target.closest("[data-context-panel-open]");
    if (openTrigger) {
      lastTrigger = openTrigger;
      panel.classList.add("is-open");
      openTrigger.setAttribute("aria-expanded", "true");
      return;
    }

    const closeTrigger = event.target.closest("[data-context-panel-close]");
    if (closeTrigger) closePanel();
  });

  document.addEventListener("keydown", (event) => {
    if (event.key === "Escape" && panel.classList.contains("is-open")) {
      closePanel();
    }
  });
}

initializeContextPanel();
