"""Synthetic order fixtures; they do not represent real payment transactions."""


def get_orders_preview() -> list[dict[str, str]]:
    return [
        {
            "number": "DEMO-ORDER-001",
            "item": "دوره مبانی توسعه محصول",
            "amount": "مبلغ نمایشی",
            "status": "موفق (نمونه)",
        },
        {
            "number": "DEMO-ORDER-002",
            "item": "آزمون مبانی برنامه‌نویسی",
            "amount": "مبلغ نمایشی",
            "status": "در انتظار (نمونه)",
        },
    ]
