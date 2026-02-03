import pytest
from reports.base import BaseReport


def test_base_report_cannot_be_instantiated():
    with pytest.raises(TypeError):
        BaseReport()
