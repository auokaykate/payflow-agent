import sys
sys.path.append("tools")

from obligations_tool import get_obligations
from currency_tool import convert_currency


def test_get_all_obligations():
    result = get_obligations()
    assert len(result) == 14


def test_filter_by_status():
    result = get_obligations(status="active")
    assert all(item["status"] == "active" for item in result)


def test_filter_by_category():
    result = get_obligations(category="insurance")
    assert all(item["category"] == "insurance" for item in result)


def test_convert_currency_success(mocker):
    mock_response = mocker.Mock()
    mock_response.status_code = 200
    mock_response.json.return_value = {
        "amount": 1.0,
        "base": "USD",
        "date": "2026-08-21",
        "rates": {"EUR": 0.86}
    }
    mocker.patch("currency_tool.requests.get", return_value=mock_response)

    result = convert_currency(100, "USD", "EUR")
    assert result == 86.0


def test_convert_currency_unsupported(mocker):
    mock_response = mocker.Mock()
    mock_response.status_code = 404
    mocker.patch("currency_tool.requests.get", return_value=mock_response)

    try:
        convert_currency(100, "USD", "RUB")
        assert False, "Ожидалась ошибка ValueError"
    except ValueError:
        pass