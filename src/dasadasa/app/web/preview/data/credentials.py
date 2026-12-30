"""Synthetic credential fixtures; no real credential is issued."""


def get_credentials_preview() -> list[dict[str, str]]:
    return [
        {
            "title": "گواهی پایان دوره نمونه",
            "number": "DEMO-CERT-0001",
            "status": "نمونه - فاقد اعتبار رسمی",
        },
    ]
