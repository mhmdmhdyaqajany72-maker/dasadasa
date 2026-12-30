const VALID_VARIANTS = new Set(["success", "warning", "danger", "info"]);
const MAX_VISIBLE_TOASTS = 4;
const DEFAULT_DURATION = 6000;

function scheduleDismiss(toast, duration) {
  const timer = window.setTimeout(() => dismissToast(toast), duration);
  toast.dataset.dismissTimer = String(timer);
}

export function dismissToast(toast) {
  if (!(toast instanceof HTMLElement)) return;
  const timer = Number(toast.dataset.dismissTimer || 0);
  if (timer) window.clearTimeout(timer);
  toast.classList.remove("is-visible");
  toast.addEventListener("transitionend", () => toast.remove(), { once: true });
  window.setTimeout(() => toast.remove(), 300);
}

export function showToast(message, variant = "info", duration = DEFAULT_DURATION) {
  const container = document.querySelector("[data-toast-container]");
  const text = String(message ?? "").trim();
  if (!container || !text) return null;

  const safeVariant = VALID_VARIANTS.has(variant) ? variant : "info";
  const toast = document.createElement("div");
  toast.className = `dasa-toast dasa-toast--${safeVariant}`;
  toast.setAttribute("role", safeVariant === "danger" ? "alert" : "status");
  toast.setAttribute("aria-atomic", "true");

  const body = document.createElement("p");
  body.className = "dasa-toast__message";
  body.textContent = text;

  const close = document.createElement("button");
  close.type = "button";
  close.className = "dasa-toast__close";
  close.setAttribute("aria-label", "بستن پیام");
  close.textContent = "×";
  close.addEventListener("click", () => dismissToast(toast));

  toast.append(body, close);
  container.append(toast);

  while (container.children.length > MAX_VISIBLE_TOASTS) {
    dismissToast(container.firstElementChild);
  }

  requestAnimationFrame(() => toast.classList.add("is-visible"));
  const timeout = Number.isFinite(duration) && duration > 0 ? duration : DEFAULT_DURATION;
  scheduleDismiss(toast, safeVariant === "danger" ? Math.max(timeout, 8000) : timeout);

  toast.addEventListener("mouseenter", () => {
    const timer = Number(toast.dataset.dismissTimer || 0);
    if (timer) window.clearTimeout(timer);
  });

  toast.addEventListener("mouseleave", () => {
    scheduleDismiss(toast, 2000);
  });

  toast.addEventListener("focusin", () => {
    const timer = Number(toast.dataset.dismissTimer || 0);
    if (timer) window.clearTimeout(timer);
  });

  toast.addEventListener("focusout", () => scheduleDismiss(toast, 3000));
  return toast;
}

document.addEventListener("dasa:toast", (event) => {
  const detail = event.detail || {};
  showToast(detail.message, detail.variant, detail.duration);
});
