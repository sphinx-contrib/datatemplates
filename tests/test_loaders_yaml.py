from sphinxcontrib.datatemplates import loaders


def test_load_yaml_multiple_documents(tmp_path):
    source = tmp_path / "sample.yaml"
    source.write_text("---\nname: Ada\n---\nname: Grace\n")

    with loaders.load_yaml(
        str(source),
        source,
        multiple_documents=True,
    ) as data:
        assert data == [{"name": "Ada"}, {"name": "Grace"}]
