from sphinxcontrib.datatemplates import helpers


def test_make_list_table_with_title_and_column_widths():
    actual = helpers.make_list_table(
        ["Name", "Age"],
        [["Ada", 37]],
        title="People",
        columns=[2, 1],
    )

    assert actual == (
        ".. list-table:: People\n"
        "   :header-rows: 1\n"
        "   :widths: 2,1\n"
        "\n"
        "   - * Name\n"
        "     * Age\n"
        "   - * Ada\n"
        "     * 37\n"
    )


def test_make_list_table_without_columns():
    actual = helpers.make_list_table(["Name"], [], title="People")

    assert ":widths:" not in actual
    assert "   - * Name\n" in actual


def test_make_list_table_from_mappings_uses_header_keys():
    actual = helpers.make_list_table_from_mappings(
        [("Name", "name"), ("Age", "age")],
        [{"name": "Ada", "age": 37}, {"name": "Grace"}],
        "People",
    )

    assert "   - * Ada\n     * 37\n" in actual
    assert "   - * Grace\n     * None\n" in actual


def test_escape_rst_escapes_non_whitespace():
    assert helpers.escape_rst("a b-c\n") == r"\a \b\-\c" + "\n"


def test_escape_rst_url_escapes_each_character():
    assert helpers.escape_rst_url("a:b") == r"a\:\b"
