"""
Technical indicators calculation module.
Provides SMA, EMA, RSI, MACD, Bollinger Bands and other common indicators.
"""

from typing import List, Optional


def sma(data: List[float], period: int = 20) -> List[Optional[float]]:
    """Simple Moving Average."""
    result = [None] * len(data)
    for i in range(period - 1, len(data)):
        result[i] = sum(data[i - period + 1 : i + 1]) / period
    return result


def ema(data: List[float], period: int = 20) -> List[Optional[float]]:
    """Exponential Moving Average."""
    result = [None] * len(data)
    multiplier = 2 / (period + 1)
    # Start with SMA for the first value
    if len(data) >= period:
        result[period - 1] = sum(data[:period]) / period
        for i in range(period, len(data)):
            result[i] = (data[i] - result[i - 1]) * multiplier + result[i - 1]
    return result


def rsi(data: List[float], period: int = 14) -> List[Optional[float]]:
    """Relative Strength Index."""
    result = [None] * len(data)
    if len(data) < period + 1:
        return result

    gains = []
    losses = []
    for i in range(1, len(data)):
        diff = data[i] - data[i - 1]
        gains.append(max(diff, 0))
        losses.append(max(-diff, 0))

    for i in range(period, len(gains)):
        avg_gain = sum(gains[i - period : i]) / period
        avg_loss = sum(losses[i - period : i]) / period
        if avg_loss == 0:
            result[i + 1] = 100.0
        else:
            rs = avg_gain / avg_loss
            result[i + 1] = 100 - (100 / (1 + rs))
    return result


def macd(
    data: List[float],
    fast: int = 12,
    slow: int = 26,
    signal: int = 9,
) -> dict:
    """MACD (Moving Average Convergence Divergence)."""
    fast_ema = ema(data, fast)
    slow_ema = ema(data, slow)

    macd_line = [None] * len(data)
    for i in range(len(data)):
        if fast_ema[i] is not None and slow_ema[i] is not None:
            macd_line[i] = fast_ema[i] - slow_ema[i]

    signal_line = ema([x for x in macd_line if x is not None], signal)

    # Align signal line with macd_line
    signal_padded = [None] * len(data)
    valid_idx = 0
    for i in range(len(data)):
        if macd_line[i] is not None:
            if valid_idx < len(signal_line) and signal_line[valid_idx] is not None:
                signal_padded[i] = signal_line[valid_idx]
            valid_idx += 1

    histogram = [None] * len(data)
    for i in range(len(data)):
        if macd_line[i] is not None and signal_padded[i] is not None:
            histogram[i] = macd_line[i] - signal_padded[i]

    return {
        "macd": macd_line,
        "signal": signal_padded,
        "histogram": histogram,
    }


def bollinger_bands(
    data: List[float],
    period: int = 20,
    std_dev: float = 2.0,
) -> dict:
    """Bollinger Bands."""
    middle = sma(data, period)
    upper = [None] * len(data)
    lower = [None] * len(data)

    for i in range(period - 1, len(data)):
        window = data[i - period + 1 : i + 1]
        std = (sum((x - middle[i]) ** 2 for x in window) / period) ** 0.5
        upper[i] = middle[i] + std_dev * std
        lower[i] = middle[i] - std_dev * std

    return {"upper": upper, "middle": middle, "lower": lower}


def volume_sma(data: List[float], period: int = 20) -> List[Optional[float]]:
    """Volume Simple Moving Average."""
    return sma(data, period)


def atr(high: List[float], low: List[float], close: List[float], period: int = 14) -> List[Optional[float]]:
    """Average True Range."""
    result = [None] * len(close)
    if len(close) < 2:
        return result

    tr_values = []
    for i in range(1, len(close)):
        tr = max(
            high[i] - low[i],
            abs(high[i] - close[i - 1]),
            abs(low[i] - close[i - 1]),
        )
        tr_values.append(tr)

    # First ATR is SMA of TR
    if len(tr_values) >= period:
        result[period] = sum(tr_values[:period]) / period
        for i in range(period, len(tr_values)):
            result[i + 1] = (result[i] * (period - 1) + tr_values[i]) / period
    return result


def stochastic(
    high: List[float],
    low: List[float],
    close: List[float],
    k_period: int = 14,
    d_period: int = 3,
) -> dict:
    """Stochastic Oscillator."""
    k = [None] * len(close)
    for i in range(k_period - 1, len(close)):
        hh = max(high[i - k_period + 1 : i + 1])
        ll = min(low[i - k_period + 1 : i + 1])
        if hh != ll:
            k[i] = ((close[i] - ll) / (hh - ll)) * 100
        else:
            k[i] = 50.0

    d = sma([x for x in k if x is not None], d_period)
    d_padded = [None] * len(k)
    valid_idx = 0
    for i in range(len(k)):
        if k[i] is not None:
            if valid_idx < len(d) and d[valid_idx] is not None:
                d_padded[i] = d[valid_idx]
            valid_idx += 1

    return {"k": k, "d": d_padded}


