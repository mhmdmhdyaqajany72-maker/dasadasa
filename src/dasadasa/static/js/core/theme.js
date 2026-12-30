const THEME_COOKIE = "dasa_theme";
const VALID_THEMES = new Set(["light", "dark"]);

export function applyTheme(theme, persist = true) {
  if (!VALID_THEMES.has(theme)) return;

  document.documentElement.dataset.bsTheme = theme;

  if (persist) {
    const secure = window.location.protocol === "https:" ? "; Secure" : "";
    document.cookie =
      THEME_COOKIE + "=" + theme + "; Path=/; Max-Age=31536000; SameSite=Lax" + secure;
  }
}

document.addEventListener("click", (event) => {
  const trigger = event.target.closest("[data-theme-toggle]");
  if (!trigger) return;

  const current = document.documentElement.dataset.bsTheme || "light";
  applyTheme(current === "dark" ? "light" : "dark");
});
