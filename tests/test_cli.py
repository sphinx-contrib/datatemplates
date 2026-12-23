import sys

from sphinxcontrib.datatemplates import cli


def test_main_without_command_prints_help(monkeypatch, capsys):
    monkeypatch.setattr(sys, "argv", ["datatemplate"])

    assert cli.main() == 1

    assert "usage:" in capsys.readouterr().out


def test_render_uses_config_options_and_data(tmp_path, monkeypatch, capsys):
    source = tmp_path / "source.json"
    source.write_text('{"name": "world"}')
    template = tmp_path / "template.j2"
    template.write_text("{{ greeting }} {{ data.name }}")
    config = tmp_path / "conf.py"
    config.write_text('greeting = "from config"')
    monkeypatch.setattr(
        sys,
        "argv",
        [
            "datatemplate",
            "--config-file",
            str(config),
            "render",
            "--option",
            "greeting:from option",
            str(template),
            str(source),
        ],
    )

    assert cli.main() is None

    assert capsys.readouterr().out.strip() == "from option world"


def test_dump_prints_loaded_data(tmp_path, monkeypatch, capsys):
    source = tmp_path / "source.json"
    source.write_text('{"name": "world"}')
    monkeypatch.setattr(
        sys,
        "argv",
        ["datatemplate", "dump", str(source)],
    )

    assert cli.main() is None

    assert capsys.readouterr().out.strip() == "{'name': 'world'}"


def test_commands_report_unknown_source_type(tmp_path, monkeypatch, capsys):
    source = tmp_path / "source.unknown"
    template = tmp_path / "template.j2"
    template.write_text("unused")

    for command in ("render", "dump"):
        arguments = ["datatemplate", command]
        if command == "render":
            arguments.append(str(template))
        arguments.append(str(source))
        monkeypatch.setattr(sys, "argv", arguments)

        assert cli.main() == 1
        assert f"Could not find loader for {source}" in capsys.readouterr().out


def test_parse_options_normalizes_keys_and_keeps_colons_in_values():
    assert cli._parse_options(["some-option:a:b", "enabled"]) == {
        "some_option": "a:b",
        "enabled": True,
    }
