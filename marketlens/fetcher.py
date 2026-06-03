"""
Market data fetcher module.
Fetches real-time and historical stock/crypto data using yfinance and free APIs.
"""

import time
import json
import urllib.request
import urllib.error
from datetime import datetime, timedelta
from typing import Dict, List, Optional, Tuple

import yfinance as yf


# Cache for API responses to avoid rate limiting
_cache: Dict[str, Tuple[any, float]] = {}
CACHE_TTL = 60  # seconds


def _get_cached(key: str) -> Optional[any]:
    """Get cached value if not expired."""
    if key in _cache:
        val, ts = _cache[key]
        if time.time() - ts < CACHE_TTL:
            return val
        del _cache[key]
    return None


def _set_cache(key: str, value: any) -> None:
    """Set cached value with timestamp."""
    _cache[key] = (value, time.time())


def validate_symbol(symbol: str) -> bool:
    """Validate a stock/crypto symbol by checking if it exists."""
    cached = _get_cached(f"valid_{symbol}")
    if cached is not None:
        return cached
    try:
        ticker = yf.Ticker(symbol)
        info = ticker.info
        exists = info is not None and info.get("regularMarketPrice") is not None
        _set_cache(f"valid_{symbol}", exists)
        return exists
    except Exception:
        return False


def get_realtime_quote(symbol: str) -> Optional[Dict]:
    """Get real-time quote for a single symbol."""
    cached = _get_cached(f"quote_{symbol}")
    if cached is not None:
        return cached

    try:
        ticker = yf.Ticker(symbol)
        info = ticker.info
        if not info:
            return None

        quote = {
            "symbol": symbol.upper(),
            "name": info.get("shortName", info.get("longName", symbol)),
            "price": info.get("regularMarketPrice", 0),
            "change": info.get("regularMarketChange", 0),
            "change_percent": info.get("regularMarketChangePercent", 0),
            "previous_close": info.get("regularMarketPreviousClose", 0),
            "open": info.get("regularMarketOpen", 0),
            "day_high": info.get("regularMarketDayHigh", 0),
            "day_low": info.get("regularMarketDayLow", 0),
            "volume": info.get("regularMarketVolume", 0),
            "market_cap": info.get("marketCap", 0),
            "pe_ratio": info.get("trailingPE", 0),
            "dividend_yield": info.get("dividendYield", 0),
            "52w_high": info.get("fiftyTwoWeekHigh", 0),
            "52w_low": info.get("fiftyTwoWeekLow", 0),
            "currency": info.get("currency", "USD"),
            "exchange": info.get("exchange", ""),
            "timestamp": datetime.now().isoformat(),
        }
        _set_cache(f"quote_{symbol}", quote)
        return quote
    except Exception as e:
        return {"symbol": symbol.upper(), "error": str(e)}


def get_batch_quotes(symbols: List[str]) -> List[Dict]:
    """Get real-time quotes for multiple symbols."""
    results = []
    for sym in symbols:
        q = get_realtime_quote(sym)
        if q:
            results.append(q)
        time.sleep(0.1)  # rate limiting
    return results


def get_historical_data(
    symbol: str,
    period: str = "1mo",
    interval: str = "1d",
) -> Optional[Dict]:
    """Get historical price data for charting."""
    cached = _get_cached(f"hist_{symbol}_{period}_{interval}")
    if cached is not None:
        return cached

    try:
        ticker = yf.Ticker(symbol)
        df = ticker.history(period=period, interval=interval)
        if df.empty:
            return None

        data = {
            "symbol": symbol.upper(),
            "period": period,
            "interval": interval,
            "dates": [str(d.date()) for d in df.index],
            "open": df["Open"].tolist(),
            "high": df["High"].tolist(),
            "low": df["Low"].tolist(),
            "close": df["Close"].tolist(),
            "volume": df["Volume"].tolist(),
        }
        _set_cache(f"hist_{symbol}_{period}_{interval}", data)
        return data
    except Exception:
        return None


def search_symbols(query: str) -> List[Dict]:
    """Search for stock symbols by name/ticker."""
    try:
        tickers = yf.Tickers(query)
        results = []
        for sym in [query]:
            try:
                t = yf.Ticker(sym)
                info = t.info
                if info and info.get("regularMarketPrice") is not None:
                    results.append({
                        "symbol": sym.upper(),
                        "name": info.get("shortName", ""),
                        "exchange": info.get("exchange", ""),
                        "type": info.get("quoteType", ""),
                    })
            except Exception:
                continue
        return results
    except Exception:
        return []


def get_market_indices() -> List[Dict]:
    """Get major market index data."""
    indices = ["^GSPC", "^DJI", "^IXIC", "^FTSE", "^N225", "000300.SS"]
    results = []
    for idx in indices:
        q = get_realtime_quote(idx)
        if q and "error" not in q:
            results.append(q)
        time.sleep(0.2)
    return results


def get_crypto_quote(symbol: str) -> Optional[Dict]:
    """Get crypto quote (maps BTC-USD etc. to yfinance format)."""
    mapped = symbol.upper()
    if not mapped.endswith("-USD") and not mapped.endswith("-USDT"):
        # Common crypto symbols
        crypto_map = {
            "BTC": "BTC-USD", "ETH": "ETH-USD", "SOL": "SOL-USD",
            "XRP": "XRP-USD", "ADA": "ADA-USD", "DOGE": "DOGE-USD",
            "DOT": "DOT-USD", "MATIC": "MATIC-USD", "AVAX": "AVAX-USD",
        }
        mapped = crypto_map.get(mapped.upper(), f"{mapped}-USD")
    return get_realtime_quote(mapped)