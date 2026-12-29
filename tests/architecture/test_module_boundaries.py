"""Architecture test placeholder for module boundary enforcement."""


def test_modules_have_independent_layers() -> None:
    """A basic structure guard; extend with import-linter rules."""
    from pathlib import Path

    root = Path(__file__).parents[2] / "src" / "dasadasa" / "modules"
    modules = [path for path in root.iterdir() if path.is_dir()]
    assert len(modules) >= 10
    for module in modules:
        for layer in ("presentation", "application", "domain", "infrastructure"):
            assert (module / layer).is_dir()
