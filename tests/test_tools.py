import sys
sys.path.append("tools")

from obligations_tool import get_obligations


def test_get_all_obligations():
    result = get_obligations()
    assert len(result) == 14


def test_filter_by_status():
    result = get_obligations(status="active")
    assert all(item["status"] == "active" for item in result)


def test_filter_by_category():
    result = get_obligations(category="insurance")
    assert all(item["category"] == "insurance" for item in result)