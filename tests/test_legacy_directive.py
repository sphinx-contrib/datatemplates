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
        ".. datatemplate::\n   :template: sample.tmpl\n",
    )

    app.builder.build_all()

    assert "ERROR: No source set for datatemplate directive" in warning.getvalue()


@pytest.mark.sphinx("html", testroot="legacy")
def test_legacy_directive_requires_template(app: SphinxTestApp, warning: StringIO):
    _write_index(
        app,
        ".. datatemplate::\n   :source: sample.json\n",
    )

    app.builder.build_all()

    assert "ERROR: No template set for datatemplate directive" in warning.getvalue()


@pytest.mark.sphinx("html", testroot="legacy")
def test_legacy_directive_loads_csv_with_headers_and_autodetected_dialect(
    app: SphinxTestApp,
):
    (app.srcdir / "templates" / "sample.tmpl").write_text("{{ data[0].name }}")
    _write_index(
        app,
        ".. datatemplate::\n"
        "   :source: sample.csv\n"
        "   :template: sample.tmpl\n"
        "   :csvheaders:\n"
        "   :csvdialect: auto\n"
        "   :encoding: utf-8\n",
    )

    app.builder.build_all()

    assert app._warncount == 0, "\n".join(app.messagelog)
    html = (app.outdir / "index.html").read_text()
    assert "Ada" in html


@pytest.mark.sphinx("html", testroot="legacy")
def test_legacy_directive_loads_csv_without_headers_or_dialect(
    app: SphinxTestApp,
):
    (app.srcdir / "sample.csv").write_text("Ada,37\n")
    (app.srcdir / "templates" / "sample.tmpl").write_text("{{ data[0][0] }}")
    _write_index(
        app,
        ".. datatemplate::\n   :source: sample.csv\n   :template: sample.tmpl\n",
    )

    app.builder.build_all()

    assert app._warncount == 0, "\n".join(app.messagelog)
    html = (app.outdir / "index.html").read_text()
    assert "Ada" in html


@pytest.mark.parametrize(
    ("csv_content", "csv_options", "template"),
    [
        ("name,age\nAda,37\n", "   :csvheaders:\n", "{{ data[0].name }}"),
        ("Ada\t37\n", "   :csvdialect: excel-tab\n", "{{ data[0][0] }}"),
    ],
)
@pytest.mark.sphinx("html", testroot="legacy")
def test_legacy_directive_supports_csv_default_and_explicit_dialects(
    app: SphinxTestApp,
    csv_content: str,
    csv_options: str,
    template: str,
):
    (app.srcdir / "sample.csv").write_text(csv_content)
    (app.srcdir / "templates" / "sample.tmpl").write_text(template)
    _write_index(
        app,
        ".. datatemplate::\n"
        "   :source: sample.csv\n"
        "   :template: sample.tmpl\n"
        f"{csv_options}",
    )

    app.builder.build_all()

    assert app._warncount == 0, "\n".join(app.messagelog)
    html = (app.outdir / "index.html").read_text()
    assert "Ada" in html


@pytest.mark.sphinx("html", testroot="legacy")
def test_legacy_directive_loads_yaml(app: SphinxTestApp):
    (app.srcdir / "templates" / "sample.tmpl").write_text("{{ data.name }}")
    _write_index(
        app,
        ".. datatemplate::\n"
        "   :source: sample.yaml\n"
        "   :template: sample.tmpl\n"
        "   :encoding: utf-8\n",
    )

    app.builder.build_all()

    assert app._warncount == 0, "\n".join(app.messagelog)
    html = (app.outdir / "index.html").read_text()
    assert "Grace" in html


@pytest.mark.sphinx("html", testroot="legacy")
def test_legacy_directive_loads_xml(app: SphinxTestApp):
    (app.srcdir / "templates" / "sample.tmpl").write_text("{{ data.tag }}")
    _write_index(
        app,
        ".. datatemplate::\n   :source: sample.xml\n   :template: sample.tmpl\n",
    )

    app.builder.build_all()

    assert app._warncount == 0, "\n".join(app.messagelog)
    html = (app.outdir / "index.html").read_text()
    assert "person" in html


@pytest.mark.sphinx("html", testroot="legacy")
def test_legacy_directive_rejects_unsupported_source_type(app: SphinxTestApp):
    _write_index(
        app,
        ".. datatemplate::\n   :source: sample.txt\n   :template: sample.tmpl\n",
    )

    with pytest.raises(NotImplementedError, match="cannot load file type"):
        app.builder.build_all()
