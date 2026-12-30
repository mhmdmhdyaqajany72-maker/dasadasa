const THEME_COOKIE = "dasa_theme";
const VALID_THEMES = new Set(["light", "dark"]);

function updateThemeControls(theme) {
  document.querySelectorAll("[data-theme-toggle]").forEach((trigger) => {
    const nextTheme = theme === "dark" ? "light" : "dark";
    trigger.setAttribute("aria-pressed", String(theme === "dark"));
    trigger.setAttribute("aria-label", nextTheme === "dark" ? "تغییر به تم تاریک" : "تغییر به تم روشن");
    trigger.dataset.currentTheme = theme;
  });
}

export function applyTheme(theme, persist = true) {
  if (!VALID_THEMES.has(theme)) return false;

  document.documentElement.dataset.bsTheme = theme;
  updateThemeControls(theme);

  if (persist) {
    const secure = window.location.protocol === "https:" ? "; Secure" : "";
    document.cookie =
      `${THEME_COOKIE}=${theme}; Path=/; Max-Age=31536000; SameSite=Lax${secure}`;
  }
  return true;
}

document.addEventListener("click", (event) => {
  const target = event.target;
  if (!(target instanceof Element)) return;
  const trigger = target.closest("[data-theme-toggle]");
  if (!trigger) return;

  const current = document.documentElement.dataset.bsTheme || "light";
  applyTheme(current === "dark" ? "light" : "dark");
});

updateThemeControls(document.documentElement.dataset.bsTheme || "light");
