/** Return form values as FormData without converting uploaded files to strings. */
export function serializeForm(form) {
  if (!(form instanceof HTMLFormElement)) {
    throw new TypeError("serializeForm expects an HTMLFormElement");
  }
  return new FormData(form);
}

/** Set an accessible busy state on a form and its submit controls. */
export function setFormBusy(form, busy) {
  if (!(form instanceof HTMLFormElement)) return;
  form.setAttribute("aria-busy", String(Boolean(busy)));
  for (const control of form.querySelectorAll('[type="submit"]')) {
    control.disabled = Boolean(busy);
  }
}
