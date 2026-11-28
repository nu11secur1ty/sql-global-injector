import requests
from unittest.mock import Mock, patch

from lib.sqlscan import sqli_scan


def test_scanner_initialization():
    scanner = sqli_scan()
    assert len(scanner.error) == 120


def test_error_patterns_are_valid():
    import re

    scanner = sqli_scan()

    for pattern in scanner.error.values():
        re.compile(pattern, re.IGNORECASE)


@patch("lib.sqlscan.requests.get")
def test_scan_handles_http_response(mock_get):
    response = Mock()
    response.text = "MySQL Error"
    response.raise_for_status.return_value = None
    mock_get.return_value = response

    scanner = sqli_scan()

    result = scanner.scan("http://127.0.0.1/test")

    assert result is True


@patch("lib.sqlscan.requests.get")
def test_scan_handles_timeout(mock_get):
    mock_get.side_effect = requests.Timeout("Connection timed out")

    scanner = sqli_scan()

    result = scanner.scan("http://127.0.0.1/test")

    assert result is False