import { queryAll } from "../core/dom.js";

/** Filter only rows/items already present in the current DOM page. */
export function initializeLocalFilters(root = document) {
  const cleanups = [];

  for (const input of queryAll("[data-local-filter]", root)) {
    const targetSelector = input.dataset.filterTarget;
    if (!targetSelector) continue;
    const items = queryAll(targetSelector, root);

    const onInput = () => {
      const term = input.value.trim().toLocaleLowerCase();
      for (const item of items) {
        const searchable = (item.dataset.filterText || item.textContent || "").toLocaleLowerCase();
        item.hidden = term.length > 0 && !searchable.includes(term);
      }
    };

    input.addEventListener("input", onInput);
    cleanups.push(() => input.removeEventListener("input", onInput));
  }

  return () => cleanups.forEach((cleanup) => cleanup());
}
