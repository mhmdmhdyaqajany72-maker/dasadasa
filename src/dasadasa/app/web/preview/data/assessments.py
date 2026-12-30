"""Synthetic assessment fixtures for interface prototyping."""


def get_assessments_preview() -> list[dict[str, object]]:
    return [
        {
            "title": "ارزیابی مبانی برنامه‌نویسی",
            "duration_minutes": 30,
            "stages": [
                {"title": "مرحله اول", "question_count": 5, "selected_count": 1},
                {"title": "مرحله دوم", "question_count": 4, "selected_count": 1},
            ],
            "question_types": ["چهارگزینه‌ای", "متنی", "فایل"],
            "result_status": "در انتظار ارزیابی",
        }
    ]
