from __future__ import annotations

from pathlib import Path
from typing import TYPE_CHECKING

import pytest

if TYPE_CHECKING:
    from sphinx.testing.util import SphinxTestApp


def _write_index(app: SphinxTestApp, content: str) -> None:
    (app.srcdir / "index.rst").write_text(content)


@pytest.mark.sphinx("html", testroot="directive-features")
def test_dynamic_load_infers_and_accepts_explicit_data_formats(
    app: SphinxTestApp,
):
    app.builder.build_all()

    assert app._warncount == 0, "\n".join(app.messagelog)
    html = (app.outdir / "index.html").read_text()
    assert "inferred" in html
    assert "explicit" in html
    dependency = (Path(app.srcdir) / "secondary.json").resolve()
    assert dependency in {Path(path) for path in app.env.dependencies["index"]}


@pytest.mark.sphinx("html", testroot="directive-invalid-format")
def test_dynamic_load_rejects_unknown_data_format(app: SphinxTestApp):
    with pytest.raises(ValueError, match="Could not find loader named 'missing'"):
        app.builder.build_all()


@pytest.mark.sphinx("html", testroot="directive-features")
def test_nodata_directive_renders_without_a_source(app: SphinxTestApp):
    _write_index(
        app,
        ".. datatemplate:nodata::\n\n"
        "   {{ 'empty' if data is none else 'not empty' }}\n",
    )

    app.builder.build_all()

    assert app._warncount == 0, "\n".join(app.messagelog)
    html = (app.outdir / "index.html").read_text()
    assert "empty" in html


@pytest.mark.sphinx("html", testroot="directive-features")
def test_import_module_uses_positional_module_name(app: SphinxTestApp):
    _write_index(
        app,
        ".. datatemplate:import-module:: json\n\n"
        '   {{ data.dumps("loaded module") }}\n',
    )

    app.builder.build_all()

    assert app._warncount == 0, "\n".join(app.messagelog)
    html = (app.outdir / "index.html").read_text()
    assert "loaded module" in html
