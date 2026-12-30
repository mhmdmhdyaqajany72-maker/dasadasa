const SAFE_METHODS = new Set(["GET", "HEAD", "OPTIONS"]);

export function addCsrfHeader(headers, method) {
  const normalizedMethod = String(method || "GET").toUpperCase();
  if (SAFE_METHODS.has(normalizedMethod)) return headers;

  const token = document.querySelector('meta[name="csrf-token"]')?.content;
  if (token) headers.set("X-CSRFToken", token);

  return headers;
}
