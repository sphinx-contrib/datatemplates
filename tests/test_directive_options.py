from types import SimpleNamespace
from unittest.mock import Mock

import pytest

from sphinxcontrib.datatemplates import directive


def test_templates_falls_back_to_builtin_loader_and_caches_it(monkeypatch):
    monkeypatch.setattr(directive, "_default_templates", None)
    templates = Mock()
    factory = Mock(return_value=templates)
    monkeypatch.setattr(directive, "BuiltinTemplateLoader", factory)
    builder = SimpleNamespace(config=SimpleNamespace(template_bridge=None))

    assert directive._templates(builder) is templates
    assert directive._templates(builder) is templates

    factory.assert_called_once_with()
    templates.init.assert_called_once_with(builder)


def test_templates_uses_configured_bridge_when_builder_has_no_templates(monkeypatch):
    monkeypatch.setattr(directive, "_default_templates", None)
    templates = Mock()
    factory = Mock(return_value=templates)
    import_object = Mock(return_value=factory)
    monkeypatch.setattr(directive, "import_object", import_object)
    builder = SimpleNamespace(
        config=SimpleNamespace(template_bridge="custom.TemplateBridge")
    )

    assert directive._templates(builder) is templates

    import_object.assert_called_once_with(
        objname="custom.TemplateBridge",
        source="template_bridge setting",
    )
    templates.init.assert_called_once_with(builder)


def test_flag_true_accepts_empty_values_and_rejects_arguments():
    assert directive.flag_true(None) is True
    assert directive.flag_true("  ") is True
    with pytest.raises(ValueError, match="no argument is allowed"):
        directive.flag_true("value")


def test_unknown_option_normalizes_values_and_flags():
    assert directive.unknown_option(" value ") == "value"
    assert directive.unknown_option(None) is True
    assert directive.unknown_option("  ") is True
    assert directive.unchanged_factory() is directive.unknown_option


def test_csv_dialect_option_accepts_known_values_and_rejects_unknown_values():
    assert directive._handle_dialect_option("auto") == "auto"
    assert directive._handle_dialect_option("excel-tab") == "excel-tab"
    with pytest.raises(ValueError):
        directive._handle_dialect_option("unknown-dialect")
