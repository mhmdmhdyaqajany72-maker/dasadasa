"""Regression tests for the shared Jinja design-system macros and assets."""

import re
from pathlib import Path

from dasadasa.app.web.templating import get_templates

REPOSITORY_ROOT = Path(__file__).resolve().parents[2]
STATIC_ROOT = REPOSITORY_ROOT / "src" / "dasadasa" / "static"


def test_core_form_macros_escape_untrusted_values() -> None:
    environment = get_templates().env
    template = environment.from_string(
        '{% from "shared/macros/forms.html" import input_field, textarea_field %}'
        '{{ input_field("عنوان", "title", value=payload) }}'
        '{{ textarea_field("توضیحات", "description", value=payload) }}'
    )

    rendered = template.render(payload="<script>alert(1)</script>")

    assert "<script>" not in rendered
    assert "&lt;script&gt;" in rendered


def test_button_macro_exposes_disabled_and_loading_states() -> None:
    environment = get_templates().env
    template = environment.from_string(
        '{% from "shared/macros/buttons.html" import button %}'
        '{{ button("غیرفعال", disabled=true) }}'
        '{{ button("در حال ذخیره", loading=true) }}'
    )

    rendered = template.render()

    assert 'disabled aria-disabled="true"' in rendered
    assert 'aria-busy="true"' in rendered


def test_progress_macro_clamps_values_to_valid_range() -> None:
    environment = get_templates().env
    template = environment.from_string(
        '{% from "shared/macros/status.html" import progress %}'
        '{{ progress(150, "پیشرفت", true, "primary", 100) }}'
        '{{ progress(-10, "پیشرفت", true, "primary", 100) }}'
    )

    rendered = template.render()

    assert 'aria-valuenow="100.0"' in rendered
    assert 'aria-valuenow="0.0"' in rendered


def test_select_and_choice_macros_render_accessible_groups() -> None:
    environment = get_templates().env
    template = environment.from_string(
        '{% from "shared/macros/forms.html" import select_field, checkbox_group, radio_group %}'
        '{{ select_field("حوزه", "area", options, selected="projects") }}'
        '{{ checkbox_group("مهارت‌ها", "skills", options, selected=["education"]) }}'
        '{{ radio_group("نوع", "kind", options, selected="projects", required=true) }}'
    )

    rendered = template.render(
        options=[
            {"value": "projects", "label": "پروژه‌ها"},
            {"value": "education", "label": "آموزش"},
        ]
    )

    assert 'aria-multiselectable="true"' not in rendered
    assert 'name="skills"' in rendered
    assert 'name="kind"' in rendered
    assert 'aria-required="true"' in rendered or "required" in rendered


def test_file_field_renders_accept_multiple_and_accessible_description() -> None:
    environment = get_templates().env
    template = environment.from_string(
        '{% from "shared/macros/forms.html" import file_field %}'
        '{{ file_field("پیوست", "documents", accept=".pdf", multiple=true, '
        'help_text="فقط PDF", max_bytes=1048576) }}'
    )

    rendered = template.render()

    assert 'type="file"' in rendered
    assert 'accept=".pdf"' in rendered
    assert "multiple" in rendered
    assert 'aria-describedby="documents-help documents-file-name"' in rendered


def test_accordion_uses_native_disclosure_semantics() -> None:
    environment = get_templates().env
    template = environment.from_string(
        '{% from "shared/macros/patterns.html" import accordion_item %}'
        '{% call accordion_item("lesson-1", "قسمت اول", true) %}<p>محتوا</p>{% endcall %}'
    )

    rendered = template.render()

    assert "<details" in rendered
    assert "<summary" in rendered
    assert "open" in rendered


def test_every_css_import_resolves_inside_static_root() -> None:
    pattern = re.compile(r'@import\s+(?:url\()?["\']([^"\']+)["\']\)?')
    for stylesheet in STATIC_ROOT.rglob("*.css"):
        for imported in pattern.findall(stylesheet.read_text(encoding="utf-8")):
            if imported.startswith(("http://", "https://", "//", "data:")):
                continue
            resolved = (stylesheet.parent / imported).resolve()
            assert STATIC_ROOT.resolve() in resolved.parents or resolved == STATIC_ROOT.resolve()
            assert resolved.is_file(), (
                f"{stylesheet.relative_to(STATIC_ROOT)} imports missing {imported}"
            )


def test_every_relative_javascript_import_resolves() -> None:
    pattern = re.compile(
        r'(?:import\s+(?:[^"\']*?\s+from\s+)?|export\s+[^"\']*?\s+from\s+)["\'](\.[^"\']+)["\']'
    )
    for module in STATIC_ROOT.rglob("*.js"):
        for imported in pattern.findall(module.read_text(encoding="utf-8")):
            resolved = (module.parent / imported).resolve()
            assert STATIC_ROOT.resolve() in resolved.parents or resolved == STATIC_ROOT.resolve()
            assert resolved.is_file(), (
                f"{module.relative_to(STATIC_ROOT)} imports missing {imported}"
            )
