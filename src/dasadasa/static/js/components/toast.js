export function showToast(message, variant = "info") {
  const container = document.querySelector("[data-toast-container]");
  if (!container) return;

  const allowedVariants = new Set(["success", "warning", "danger", "info"]);
  const safeVariant = allowedVariants.has(variant) ? variant : "info";

  const toast = document.createElement("div");
  toast.className = "toast show";
  toast.setAttribute("role", safeVariant === "danger" ? "alert" : "status");
  toast.setAttribute("aria-live", safeVariant === "danger" ? "assertive" : "polite");

  const body = document.createElement("div");
  body.className = "toast-body";
  body.textContent = String(message);

  const close = document.createElement("button");
  close.type = "button";
  close.className = "btn-close ms-2";
  close.setAttribute("aria-label", "بستن");
  close.addEventListener("click", () => toast.remove());

  toast.append(body, close);
  container.append(toast);
}

document.addEventListener("dasa:toast", (event) => {
  const detail = event.detail || {};
  showToast(detail.message || "", detail.variant || "info");
});
