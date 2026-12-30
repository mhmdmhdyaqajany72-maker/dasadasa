"""Synthetic legal-organization fixtures for UI development."""


def get_organizations_preview() -> list[dict[str, str]]:
    return [
        {"name": "دانشگاه نمونه", "kind": "دانشگاه", "status": "تأییدشده"},
        {"name": "شرکت فناوری نمونه", "kind": "شرکت", "status": "در انتظار بررسی"},
    ]
