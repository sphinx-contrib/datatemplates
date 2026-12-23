from __future__ import annotations

from typing import TYPE_CHECKING

import pytest

if TYPE_CHECKING:
    from io import StringIO
    from sphinx.testing.util import SphinxTestApp


def _write_index(app: SphinxTestApp, content: str) -> None:
    (app.srcdir / "index.rst").write_text(content)


@pytest.mark.sphinx("html", testroot="legacy")
def test_legacy_directive_renders_template(app: SphinxTestApp):
    app.builder.build_all()

    assert app._warncount == 0, "\n".join(app.messagelog)
    html = (app.outdir / "index.html").read_text()
    assert "Hello Ada" in html


@pytest.mark.sphinx("html", testroot="legacy")
def test_legacy_directive_requires_source(app: SphinxTestApp, warning: StringIO):
    _write_index(
        app,
        ".. datatemplate::\n"
        "   :template: sample.tmpl\n",
    )

    app.builder.build_all()

    assert "ERROR: No source set for datatemplate directive" in warning.getvalue()


@pytest.mark.sphinx("html", testroot="legacy")
def test_legacy_directive_requires_template(app: SphinxTestApp, warning: StringIO):
    _write_index(
        app,
        ".. datatemplate::\n"
        "   :source: sample.json\n",
    )

    app.builder.build_all()

    assert "ERROR: No template set for datatemplate directive" in warning.getvalue()
