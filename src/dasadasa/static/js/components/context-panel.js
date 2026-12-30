const MOBILE_QUERY = "(max-width: 991.98px)";
const FOCUSABLE = [
  "a[href]",
  "button:not([disabled])",
  "input:not([disabled])",
  "select:not([disabled])",
  "textarea:not([disabled])",
  "[tabindex]:not([tabindex='-1'])",
].join(",");

function initializeContextPanel() {
  const panel = document.querySelector("[data-context-panel]");
  if (!panel) return;

  const backdrop = document.querySelector("[data-context-panel-backdrop]");
  const openTriggers = Array.from(document.querySelectorAll("[data-context-panel-open]"));
  const closeTriggers = Array.from(panel.querySelectorAll("[data-context-panel-close]"));
  const mobile = window.matchMedia(MOBILE_QUERY);
  let lastTrigger = null;
  let isOpen = false;

  function updateTriggers(open) {
    openTriggers.forEach((trigger) => trigger.setAttribute("aria-expanded", String(open)));
  }

  function focusables() {
    return Array.from(panel.querySelectorAll(FOCUSABLE))
      .filter((element) => !element.hasAttribute("hidden"));
  }

  function close(restoreFocus = true) {
    if (!isOpen) return;
    isOpen = false;
    panel.classList.remove("is-open");
    panel.setAttribute("aria-hidden", "true");
    panel.inert = true;
    if (backdrop) {
      backdrop.classList.remove("is-visible");
      window.setTimeout(() => {
        if (!isOpen) backdrop.hidden = true;
      }, 200);
    }
    updateTriggers(false);
    document.body.classList.remove("dasa-has-open-drawer");
    if (restoreFocus && lastTrigger instanceof HTMLElement) lastTrigger.focus();
  }

  function open(trigger) {
    if (!mobile.matches || isOpen) return;
    if (trigger instanceof HTMLElement) lastTrigger = trigger;
    isOpen = true;
    panel.inert = false;
    panel.setAttribute("aria-hidden", "false");
    panel.classList.add("is-open");
    if (backdrop) {
      backdrop.hidden = false;
      requestAnimationFrame(() => backdrop.classList.add("is-visible"));
    }
    updateTriggers(true);
    document.body.classList.add("dasa-has-open-drawer");
    const target = panel.querySelector("[data-context-panel-close]") || focusables()[0] || panel;
    requestAnimationFrame(() => target.focus());
  }

  function syncViewport() {
    if (mobile.matches) {
      if (!isOpen) {
        panel.classList.remove("is-open");
        panel.setAttribute("aria-hidden", "true");
        panel.inert = true;
      }
    } else {
      isOpen = false;
      panel.classList.remove("is-open");
      panel.removeAttribute("aria-hidden");
      panel.inert = false;
      if (backdrop) {
        backdrop.hidden = true;
        backdrop.classList.remove("is-visible");
      }
      updateTriggers(false);
      document.body.classList.remove("dasa-has-open-drawer");
    }
  }

  openTriggers.forEach((trigger) => trigger.addEventListener("click", () => open(trigger)));
  closeTriggers.forEach((trigger) => trigger.addEventListener("click", () => close()));
  backdrop?.addEventListener("click", () => close());

  document.addEventListener("keydown", (event) => {
    if (!isOpen || !mobile.matches) return;
    if (event.key === "Escape") {
      event.preventDefault();
      close();
      return;
    }
    if (event.key !== "Tab") return;

    const items = focusables();
    if (!items.length) {
      event.preventDefault();
      panel.focus();
      return;
    }
    const first = items[0];
    const last = items[items.length - 1];
    if (event.shiftKey && (document.activeElement === first || !panel.contains(document.activeElement))) {
      event.preventDefault();
      last.focus();
    } else if (!event.shiftKey && document.activeElement === last) {
      event.preventDefault();
      first.focus();
    }
  });

  mobile.addEventListener?.("change", syncViewport);
  syncViewport();
}

initializeContextPanel();
