from dasadasa.app.web.templating import get_templates


def test_all_templates_compile() -> None:
    templates = get_templates()
    names = templates.env.list_templates()

    assert names
    for name in names:
        templates.env.get_template(name)


def test_html_templates_escape_untrusted_values() -> None:
    templates = get_templates()
    template = templates.env.from_string("{{ value }}")

    rendered = template.render(value="<script>alert(1)</script>")

    assert "<script>" not in rendered
    assert "&lt;script&gt;" in rendered
