"""Synthetic competition fixtures for interface prototyping."""


def get_competitions_preview() -> list[dict[str, object]]:
    return [
        {
            "title": "چالش طراحی راهکار نمونه",
            "registration_capacity": 100,
            "registered_count": 64,
            "registration_status": "ثبت‌نام باز",
            "competition_status": "شروع‌نشده",
            "individual": True,
        }
    ]
