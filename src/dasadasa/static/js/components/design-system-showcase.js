const messages = {
  success: "عملیات نمونه با موفقیت انجام شد.",
  info: "این پیام فقط برای نمایش Toast است.",
  danger: "این یک خطای آزمایشی است و داده‌ای تغییر نکرده است.",
  warning: "این یک هشدار نمایشی است.",
};

document.addEventListener("click", (event) => {
  const target = event.target;
  if (!(target instanceof Element)) return;
  const trigger = target.closest("[data-dasa-toast-demo]");
  if (!trigger) return;

  const variant = trigger.dataset.dasaToastDemo || "info";
  const message = messages[variant] || messages.info;
  document.dispatchEvent(
    new CustomEvent("dasa:toast", {
      detail: { message, variant },
    }),
  );
});
