/** Client-side UX helper only; server-side validation remains authoritative. */
export function bindNativeValidation(form) {
  if (!(form instanceof HTMLFormElement)) return () => {};

  const onSubmit = (event) => {
    if (!form.checkValidity()) {
      event.preventDefault();
      event.stopPropagation();
      form.classList.add("was-validated");
      form.reportValidity();
    }
  };

  form.addEventListener("submit", onSubmit);
  return () => form.removeEventListener("submit", onSubmit);
}
