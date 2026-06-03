"""Tests for MarketLens-CLI."""

import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

import pytest
from marketlens.indicators import sma, ema, rsi, macd, bollinger_bands


class TestIndicators:
    """Test technical indicator calculations."""

    def test_sma(self):
        data = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
        result = sma(data, 3)
        assert result[0] is None
        assert result[1] is None
        assert result[2] == 2.0  # (1+2+3)/3
        assert result[9] == 9.0  # (8+9+10)/3

    def test_sma_period_larger_than_data(self):
        data = [1, 2, 3]
        result = sma(data, 5)
        assert all(r is None for r in result)

    def test_ema(self):
        data = [1, 2, 3, 4, 5]
        result = ema(data, 3)
        assert result[0] is None
        assert result[1] is None
        assert result[2] == 2.0  # SMA start
        assert result[3] is not None
        assert result[4] is not None

    def test_rsi_all_up(self):
        data = [10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20,
                21, 22, 23, 24, 25, 26, 27, 28, 29, 30]
        result = rsi(data, 14)
        # RSI should be 100 when all gains
        assert result[-1] == 100.0

    def test_rsi_all_down(self):
        data = [30, 29, 28, 27, 26, 25, 24, 23, 22, 21, 20,
                19, 18, 17, 16, 15, 14, 13, 12, 11, 10]
        result = rsi(data, 14)
        # RSI should be 0 when all losses
        assert result[-1] == 0.0

    def test_macd_structure(self):
        data = [10 + i * 0.5 for i in range(50)]
        result = macd(data)
        assert "macd" in result
        assert "signal" in result
        assert "histogram" in result
        assert len(result["macd"]) == len(data)

    def test_macd_values(self):
        data = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10,
                11, 12, 13, 14, 15, 16, 17, 18, 19, 20,
                21, 22, 23, 24, 25, 26, 27, 28, 29, 30]
        result = macd(data)
        assert any(v is not None for v in result["macd"])

    def test_bollinger_bands(self):
        data = [10 + i * 0.1 for i in range(30)]
        result = bollinger_bands(data)
        assert "upper" in result
        assert "middle" in result
        assert "lower" in result
        # Upper should be > lower
        for i in range(len(data)):
            if result["upper"][i] is not None and result["lower"][i] is not None:
                assert result["upper"][i] > result["lower"][i]

    def test_empty_data(self):
        assert sma([], 5) == []
        assert ema([], 5) == []
        result = rsi([], 14)
        assert result == []


class TestFetcher:
    """Test data fetcher (using mock data)."""

    def test_validate_symbol_invalid(self):
        from marketlens.fetcher import validate_symbol
        # Invalid symbol should not raise
        assert validate_symbol("THISISNOTAREALSYM") == False

    def test_get_realtime_quote_invalid(self):
        from marketlens.fetcher import get_realtime_quote
        q = get_realtime_quote("INVALID123456")
        assert q is None or "error" in q