const MOBILE_QUERY = "(max-width: 991.98px)";
const FOCUSABLE = [
  "a[href]",
  "button:not([disabled])",
  "input:not([disabled])",
  "select:not([disabled])",
  "textarea:not([disabled])",
  "[tabindex]:not([tabindex='-1'])",
].join(",");

function initializeSidebar() {
  const sidebar = document.querySelector("[data-sidebar]");
  if (!sidebar) return;

  const backdrop = document.querySelector("[data-sidebar-backdrop]");
  const triggers = Array.from(document.querySelectorAll("[data-sidebar-toggle]"));
  const closeButtons = Array.from(sidebar.querySelectorAll("[data-sidebar-close]"));
  const mobile = window.matchMedia(MOBILE_QUERY);
  let lastTrigger = null;
  let isOpen = false;

  function setTriggersExpanded(expanded) {
    triggers.forEach((trigger) => trigger.setAttribute("aria-expanded", String(expanded)));
  }

  function focusables() {
    return Array.from(sidebar.querySelectorAll(FOCUSABLE))
      .filter((element) => !element.hasAttribute("hidden") && element.getAttribute("aria-hidden") !== "true");
  }

  function setDesktopState() {
    isOpen = false;
    sidebar.classList.remove("is-open");
    sidebar.removeAttribute("aria-hidden");
    sidebar.inert = false;
    if (backdrop) {
      backdrop.hidden = true;
      backdrop.classList.remove("is-visible");
    }
    setTriggersExpanded(false);
    document.body.classList.remove("dasa-has-open-drawer");
  }

  function setMobileClosedState() {
    isOpen = false;
    sidebar.classList.remove("is-open");
    sidebar.setAttribute("aria-hidden", "true");
    sidebar.inert = true;
    if (backdrop) {
      backdrop.classList.remove("is-visible");
      backdrop.hidden = true;
    }
    setTriggersExpanded(false);
    document.body.classList.remove("dasa-has-open-drawer");
  }

  function openDrawer(trigger) {
    if (!mobile.matches || isOpen) return;
    if (trigger instanceof HTMLElement) lastTrigger = trigger;

    window.dispatchEvent(new CustomEvent("dasa:drawer-open", { detail: { source: "sidebar" } }));

    isOpen = true;
    sidebar.inert = false;
    sidebar.setAttribute("aria-hidden", "false");
    sidebar.classList.add("is-open");
    if (backdrop) {
      backdrop.hidden = false;
      requestAnimationFrame(() => backdrop.classList.add("is-visible"));
    }
    setTriggersExpanded(true);
    document.body.classList.add("dasa-has-open-drawer");

    const target = sidebar.querySelector("[data-sidebar-close]") || focusables()[0] || sidebar;
    requestAnimationFrame(() => target.focus());
  }

  function closeDrawer(restoreFocus = true) {
    if (!isOpen) return;
    isOpen = false;
    sidebar.classList.remove("is-open");
    sidebar.setAttribute("aria-hidden", "true");
    sidebar.inert = true;
    if (backdrop) {
      backdrop.classList.remove("is-visible");
      window.setTimeout(() => {
        if (!isOpen) backdrop.hidden = true;
      }, 200);
    }
    setTriggersExpanded(false);
    document.body.classList.remove("dasa-has-open-drawer");
    if (restoreFocus && lastTrigger instanceof HTMLElement) lastTrigger.focus();
  }

  function syncViewport() {
    if (mobile.matches) {
      if (!isOpen) setMobileClosedState();
    } else {
      setDesktopState();
    }
  }

  triggers.forEach((trigger) => {
    trigger.addEventListener("click", () => {
      if (!mobile.matches) return;
      if (isOpen) closeDrawer(false);
      else openDrawer(trigger);
    });
  });

  closeButtons.forEach((button) => button.addEventListener("click", () => closeDrawer()));
  backdrop?.addEventListener("click", () => closeDrawer());

  sidebar.addEventListener("click", (event) => {
    const target = event.target;
    if (!(target instanceof Element)) return;
    if (target.closest("a[href]") && mobile.matches) closeDrawer(false);
  });

  window.addEventListener("dasa:drawer-open", (event) => {
    if (event.detail?.source !== "sidebar") closeDrawer(false);
  });

  document.addEventListener("keydown", (event) => {
    if (!isOpen || !mobile.matches) return;

    if (event.key === "Escape") {
      event.preventDefault();
      closeDrawer();
      return;
    }

    if (event.key !== "Tab") return;
    const items = focusables();
    if (items.length === 0) {
      event.preventDefault();
      sidebar.focus();
      return;
    }

    const first = items[0];
    const last = items[items.length - 1];
    if (event.shiftKey && (document.activeElement === first || !sidebar.contains(document.activeElement))) {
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

initializeSidebar();
