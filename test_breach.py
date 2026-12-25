from unittest.mock import patch
import requests
from passguard import check_breach

SUFFIX = "1E4C9B93F3F0682250B6CF8331B7EE68FD8"  # for "password"

@patch("passguard.requests.get")
def test_breached(mock_get):
    mock_get.return_value.text = f"{SUFFIX}:42"
    assert check_breach("password") == 42
    url = mock_get.call_args[0][0]
    assert url.endswith("/range/5BAA6")

@patch("passguard.requests.get")
def test_not_breached(mock_get):
    mock_get.return_value.text = "0" * 35 + ":3"
    assert check_breach("password") == 0

@patch("passguard.requests.get")
def test_offline(mock_get):
    mock_get.side_effect = requests.ConnectionError
    assert check_breach("password") is None