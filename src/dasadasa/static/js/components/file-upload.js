import { validateSelectedFile } from "../core/uploads.js";
import { queryAll } from "../core/dom.js";

/** Display selected file names and lightweight client-side constraints. */
export function initializeFileUploads(root = document) {
  const cleanups = [];

  for (const input of queryAll('input[type="file"][data-file-name-target]', root)) {
    const target = root.querySelector(input.dataset.fileNameTarget);
    const onChange = () => {
      const file = input.files?.[0];
      if (!file) {
        if (target) target.textContent = "";
        input.setCustomValidity("");
        return;
      }

      const result = validateSelectedFile(input, file);
      input.setCustomValidity(result.message);
      if (target) target.textContent = result.valid ? file.name : result.message;
    };
    input.addEventListener("change", onChange);
    cleanups.push(() => input.removeEventListener("change", onChange));
  }

  return () => cleanups.forEach((cleanup) => cleanup());
}
