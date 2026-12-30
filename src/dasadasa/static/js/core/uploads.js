/** Validate a selected file against UI hints; this is not a security check. */
export function validateSelectedFile(input, file) {
  if (!(input instanceof HTMLInputElement) || input.type !== "file" || !file) {
    return { valid: false, message: "فایل معتبری انتخاب نشده است." };
  }

  const maxBytes = Number(input.dataset.maxBytes || 0);
  if (maxBytes > 0 && file.size > maxBytes) {
    return { valid: false, message: "حجم فایل از حد مجاز بیشتر است." };
  }

  const accepted = (input.accept || "")
    .split(",")
    .map((item) => item.trim().toLowerCase())
    .filter(Boolean);
  if (accepted.length > 0) {
    const matches = accepted.some((item) => {
      if (item.startsWith(".")) return file.name.toLowerCase().endsWith(item);
      if (item.endsWith("/*")) return file.type.startsWith(item.slice(0, -1));
      return file.type.toLowerCase() === item;
    });
    if (!matches) return { valid: false, message: "نوع فایل انتخاب‌شده مجاز نیست." };
  }

  return { valid: true, message: "" };
}
