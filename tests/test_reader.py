import pytest
from utils.reader import load_data_from_files


def test_load_data_success(tmp_path):
    file = tmp_path / "data.csv"
    file.write_text(
        "country,gdp\n"
        "A,100\n"
        "B,200\n"
    )

    result = load_data_from_files([str(file)])

    assert len(result) == 2
    assert result[0]["country"] == "A"

def test_load_data_file_not_found():
    with pytest.raises(SystemExit):
        load_data_from_files(["not_exists.csv"])
