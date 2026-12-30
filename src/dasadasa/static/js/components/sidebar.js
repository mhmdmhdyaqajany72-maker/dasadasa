function initializeSidebar() {
  const sidebar = document.querySelector("[data-sidebar]");
  if (!sidebar) return;

  let lastTrigger = null;

  function closeSidebar() {
    sidebar.classList.remove("is-open");
    lastTrigger?.setAttribute("aria-expanded", "false");
    lastTrigger?.focus();
  }

  document.addEventListener("click", (event) => {
    const trigger = event.target.closest("[data-sidebar-toggle]");
    if (trigger) {
      lastTrigger = trigger;
      const isOpen = sidebar.classList.toggle("is-open");
      trigger.setAttribute("aria-expanded", String(isOpen));
      return;
    }

    if (
      sidebar.classList.contains("is-open")
      && !event.target.closest("[data-sidebar], [data-sidebar-toggle]")
    ) {
      closeSidebar();
    }
  });

  document.addEventListener("keydown", (event) => {
    if (event.key === "Escape" && sidebar.classList.contains("is-open")) {
      closeSidebar();
    }
  });
}

initializeSidebar();
