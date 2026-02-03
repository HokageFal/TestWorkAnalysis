from main import REPORT_REGISTRY


def test_unknown_report():
    assert REPORT_REGISTRY.get("unknown") is None
