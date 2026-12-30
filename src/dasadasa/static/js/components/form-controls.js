/** Small progressive-enhancement behaviours for shared form controls. */
function initializeCharacterCounters(root = document) {
  root.querySelectorAll("[data-dasa-character-count]").forEach((control) => {
    if (control.dataset.dasaCounterReady === "true") return;
    control.dataset.dasaCounterReady = "true";

    const output = root.querySelector(`[data-dasa-character-output="${control.id}"]`);
    const maximum = Number(control.dataset.maxLength || control.maxLength || 0);
    if (!output || maximum <= 0) return;

    const update = () => {
      const current = Array.from(control.value).length;
      const formatter = new Intl.NumberFormat("fa-IR");
      output.textContent = `${formatter.format(current)} از ${formatter.format(maximum)} نویسه`;
      output.dataset.overLimit = String(current > maximum);
    };

    control.addEventListener("input", update);
    update();
  });
}

function initializePasswordToggles(root = document) {
  root.querySelectorAll("[data-dasa-password-toggle]").forEach((button) => {
    if (button.dataset.dasaPasswordReady === "true") return;
    button.dataset.dasaPasswordReady = "true";

    const inputId = button.dataset.dasaPasswordToggle;
    const input = inputId
      ? root.getElementById?.(inputId) || root.querySelector(`#${CSS.escape(inputId)}`)
      : null;
    if (!(input instanceof HTMLInputElement)) return;

    const eye = button.querySelector("[data-dasa-password-eye]");
    const eyeOff = button.querySelector("[data-dasa-password-eye-off]");

    button.addEventListener("click", () => {
      const reveal = input.type === "password";
      input.type = reveal ? "text" : "password";
      button.setAttribute("aria-pressed", String(reveal));
      button.setAttribute("aria-label", reveal ? "پنهان کردن رمز عبور" : "نمایش رمز عبور");
      if (eye) eye.hidden = reveal;
      if (eyeOff) eyeOff.hidden = !reveal;
      input.focus();
    });
  });
}

function initializeDismissibleAlerts(root = document) {
  root.addEventListener("click", (event) => {
    const target = event.target;
    if (!(target instanceof Element)) return;
    const trigger = target.closest("[data-dasa-dismiss]");
    if (!trigger) return;
    trigger.closest(".dasa-alert")?.remove();
  });
}

export function initializeFormControls(root = document) {
  initializeCharacterCounters(root);
  initializePasswordToggles(root);
  initializeDismissibleAlerts(root);
}

if (document.readyState === "loading") {
  document.addEventListener("DOMContentLoaded", () => initializeFormControls(), { once: true });
} else {
  initializeFormControls();
}
