import pathlib

from sphinxcontrib.datatemplates import loaders


def get_source_path(source):
    return (pathlib.Path('doc') / 'source' / source).resolve()


def test_load_csv():
    source = 'sample.csv'
    abs_path = get_source_path(source)
    with loaders.load_csv(source, abs_path, dialect='excel-tab') as data:
        assert len(data) == 4
        assert data[0] == ['a', 'b', 'c']


def test_load_csv_with_headers_and_autodetected_dialect(tmp_path):
    source = tmp_path / "sample.csv"
    source.write_text("name;age\nAda;37\n")

    with loaders.load_csv(
        str(source),
        source,
        headers=True,
        dialect="auto",
    ) as data:
        assert data == [{"name": "Ada", "age": "37"}]
