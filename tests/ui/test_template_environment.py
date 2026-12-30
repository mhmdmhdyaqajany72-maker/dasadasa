from jinja2 import DictLoader

from dasadasa.app.web.templating import get_templates


def test_all_templates_compile() -> None:
    templates = get_templates()
    names = templates.env.list_templates()

    assert names
    for name in names:
        templates.env.get_template(name)


def test_html_templates_escape_untrusted_values() -> None:
    templates = get_templates()
    environment = templates.env.overlay(
        loader=DictLoader({"escape_test.html": "{{ value }}"})
    )
    template = environment.get_template("escape_test.html")

    rendered = template.render(value="<script>alert(1)</script>")

    assert "<script>" not in rendered
    assert "&lt;script&gt;" in rendered
