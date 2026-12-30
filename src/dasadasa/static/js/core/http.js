import { addCsrfHeader } from "./csrf.js";

export async function request(url, options = {}) {
  const target = new URL(url, window.location.origin);
  if (target.origin !== window.location.origin) {
    throw new TypeError("Cross-origin requests are not supported by this helper.");
  }

  const method = String(options.method || "GET").toUpperCase();
  const headers = new Headers(options.headers || {});
  addCsrfHeader(headers, method);

  return fetch(target, {
    ...options,
    method,
    headers,
    credentials: "same-origin",
  });
}
