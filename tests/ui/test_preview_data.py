"""Determinism checks for synthetic frontend preview fixtures."""

from dasadasa.app.web.preview.data.assessments import get_assessments_preview
from dasadasa.app.web.preview.data.competitions import get_competitions_preview
from dasadasa.app.web.preview.data.dashboard import get_dashboard_preview
from dasadasa.app.web.preview.data.education import get_courses_preview
from dasadasa.app.web.preview.data.projects import get_projects_preview


def test_preview_fixtures_are_deterministic() -> None:
    assert get_dashboard_preview() == get_dashboard_preview()
    assert get_courses_preview() == get_courses_preview()
    assert get_projects_preview() == get_projects_preview()
    assert get_assessments_preview() == get_assessments_preview()
    assert get_competitions_preview() == get_competitions_preview()


def test_course_fixture_preserves_free_lesson_rule() -> None:
    course = get_courses_preview()[0]
    parts = course["parts"]

    assert [part["free"] for part in parts[:3]] == [True, True, True]
    assert parts[3]["free"] is False
