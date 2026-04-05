import unittest
from unittest.mock import patch

from calculator_mcp.server import calculate, get_weather


class CalculatorTests(unittest.TestCase):
    def test_calculates_expression(self) -> None:
        self.assertEqual(calculate("(2 + 3) * 4")["result"], 20)

    def test_rejects_division_by_zero(self) -> None:
        with self.assertRaises(ValueError):
            calculate("10 / 0")

    def test_rejects_invalid_expression(self) -> None:
        with self.assertRaises(ValueError):
            calculate("__import__('os').system('dir')")

    @patch("calculator_mcp.server.urlopen")
    def test_get_weather_returns_json_payload(self, mock_urlopen) -> None:
        mock_response = mock_urlopen.return_value.__enter__.return_value
        mock_response.read.return_value = b'{"temperature": 22, "condition": "sunny"}'

        result = get_weather()

        self.assertEqual(result["weather"]["temperature"], 22)
        self.assertEqual(result["weather"]["condition"], "sunny")


if __name__ == "__main__":
    unittest.main()
