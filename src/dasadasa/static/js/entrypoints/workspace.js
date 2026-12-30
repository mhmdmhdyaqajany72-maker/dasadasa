import "../core/init.js";
import "../components/sidebar.js";
import "../components/context-panel.js";
import "../components/toast.js";
import "../components/tooltips.js";
import "../components/form-controls.js";
import { initializeLocalFilters } from "../components/filters.js";
import { initializeFileUploads } from "../components/file-upload.js";
import { initializeDataTables } from "../components/data-table.js";

document.addEventListener("DOMContentLoaded", () => {
  initializeLocalFilters();
  initializeFileUploads();
  initializeDataTables();
});
