from reports.average_gdp import AverageGDPReport


def test_average_gdp_normal():
    data = [
        {"country": "A", "gdp": "100"},
        {"country": "A", "gdp": "300"},
        {"country": "B", "gdp": "200"},
    ]

    report = AverageGDPReport()
    result = report.calculate(data)

    assert result[0][1] == "A"
    assert result[0][2] == "200.00"


def test_average_gdp_invalid_rows():
    data = [
        {"country": "A", "gdp": "100"},
        {"country": "A", "gdp": "oops"},
        {"country": "B"},                   
    ]

    report = AverageGDPReport()
    result = report.calculate(data)

    assert len(result) == 1
    assert result[0][1] == "A"
