import { queryAll } from "../core/dom.js";

/** Add a consistent marker to tables; sorting and paging remain server-owned. */
export function initializeDataTables(root = document) {
  for (const table of queryAll("[data-dasa-table]", root)) {
    table.dataset.dasaTableReady = "true";
    const rows = table.querySelectorAll("tbody tr");
    table.dataset.visibleRows = String(rows.length);
  }
}
