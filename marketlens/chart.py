"""
Terminal chart rendering module.
Renders candlestick charts, line charts, and bar charts in the terminal.
"""

import math
from typing import Dict, List, Optional, Tuple

from rich.color import Color
from rich.text import Text
from rich.style import Style


def _normalize(data: List[float], min_h: float, max_h: float) -> List[float]:
    """Normalize data to fit within [min_h, max_h]."""
    if not data:
        return []
    mn = min(x for x in data if x is not None)
    mx = max(x for x in data if x is not None)
    if mx == mn:
        return [min_h] * len(data)
    return [min_h + (x - mn) / (mx - mn) * (max_h - min_h) if x is not None else min_h for x in data]


def render_ohlc_chart(
    data: Dict,
    width: int = 60,
    height: int = 16,
    show_volume: bool = True,
) -> str:
    """Render a candlestick chart in the terminal using Unicode block characters."""
    closes = data.get("close", [])
    if not closes or len(closes) < 2:
        return "[yellow]Insufficient data for chart[/yellow]"

    opens = data.get("open", closes)
    highs = data.get("high", closes)
    lows = data.get("low", closes)

    n = len(closes)
    chart_width = width - 12  # Leave room for labels

    # Sample data if too many points
    if n > chart_width:
        step = n / chart_width
        indices = [min(int(i * step), n - 1) for i in range(chart_width)]
    else:
        indices = list(range(n))

    sampled_close = [closes[i] for i in indices]
    sampled_open = [opens[i] for i in indices]
    sampled_high = [highs[i] for i in indices]
    sampled_low = [lows[i] for i in indices]

    # Determine price range
    all_prices = sampled_high + sampled_low
    min_price = min(all_prices)
    max_price = max(all_prices)
    price_range = max_price - min_price
    if price_range == 0:
        price_range = 1
    padding = price_range * 0.05
    min_price -= padding
    max_price += padding

    chart_lines = []
    volume_height = 3 if show_volume else 0
    candle_height = height - 2 - volume_height  - 1  # border + labels

    # Draw chart from top to bottom
    for row in range(candle_height):
        line = ""
        price_level = max_price - (row / candle_height) * (max_price - min_price)
        price_label = f"{price_level:>8.2f} "

        for i, idx in enumerate(indices):
            o = sampled_open[i]
            c = sampled_close[i]
            h = sampled_high[i]
            lw = sampled_low[i]

            is_up = c >= o

            # Calculate positions
            high_pos = int((max_price - h) / (max_price - min_price) * candle_height)
            low_pos = int((max_price - lw) / (max_price - min_price) * candle_height)
            open_pos = int((max_price - o) / (max_price - min_price) * candle_height)
            close_pos = int((max_price - c) / (max_price - min_price) * candle_height)

            if is_up:
                body_top = close_pos
                body_bottom = open_pos
            else:
                body_top = open_pos
                body_bottom = close_pos

            char = " "
            if row == high_pos and row == low_pos:
                char = "│"
            elif row == high_pos:
                char = "╵" if is_up else "╷"
            elif row == low_pos:
                char = "╷" if is_up else "╵"
            elif high_pos < row < low_pos:
                if body_top <= row <= body_bottom:
                    char = "█" if is_up else "▓"
                else:
                    char = "│"

            if is_up:
                color = "\033[32m"  # Green
            else:
                color = "\033[31m"  # Red

            if char != " ":
                line += f"{color}{char}\033[0m"
            else:
                line += " "

        chart_lines.append(price_label + line)

    # Add volume bars
    if show_volume and data.get("volume"):
        volumes = data["volume"]
        sampled_vol = [volumes[i] if i < len(volumes) else 0 for i in indices]
        max_vol = max(sampled_vol) if sampled_vol else 1

        vol_label = f"{'Vol':>8} "
        chart_lines.append(vol_label)

        for row in range(volume_height):
            vol_line = " " * 9
            for i, idx in enumerate(indices):
                vol = sampled_vol[i] if i < len(sampled_vol) else 0
                vol_ratio = vol / max_vol
                vol_rows = int(vol_ratio * volume_height)
                if volume_height - row <= vol_rows:
                    vol_line += "▄"
                else:
                    vol_line += " "
            chart_lines.append(vol_line)

    # Add date labels at bottom
    date_line = " " * 9
    if data.get("dates"):
        dates = data["dates"]
        sampled_dates = [dates[i] if i < len(dates) else "" for i in indices]
        # Show first, middle, last dates
        step_labels = len(indices) // 3
        for i, d in enumerate(sampled_dates):
            if i == 0 or i == len(sampled_dates) - 1 or (step_labels > 0 and i % step_labels == 0):
                short_date = d[-5:] if len(d) > 5 else d
                date_line += short_date
                # Skip remaining chars for this date
                remaining = len(short_date) - 1
                for _ in range(remaining):
                    if i < len(indices) - 1:
                        date_line += " "
            else:
                date_line += " "
    chart_lines.append(date_line)

    return "\n".join(chart_lines)


def render_line_chart(
    data: List[float],
    width: int = 50,
    height: int = 10,
    label: str = "",
    show_values: bool = False,
) -> str:
    """Render a simple line chart."""
    if not data or len(data) < 2:
        return "[yellow]Insufficient data[/yellow]"

    n = len(data)
    chart_w = width - 10

    if n > chart_w:
        step = n / chart_w
        indices = [min(int(i * step), n - 1) for i in range(chart_w)]
    else:
        indices = list(range(n))

    values = [data[i] for i in indices]
    mn = min(values)
    mx = max(values)
    rng = mx - mn if mx != mn else 1

    lines = []
    for row in range(height):
        price_level = mx - (row / height) * rng
        label_str = f"{price_level:>8.2f} " if row % 2 == 0 else " " * 9

        for i in range(len(values)):
            v = values[i]
            v_pos = int((mx - v) / rng * height)
            c = "●" if v_pos == row else " "

            if v_pos == row:
                # Check if next point is higher/lower for connecting line
                if i < len(values) - 1:
                    next_pos = int((mx - values[i + 1]) / rng * height)
                    if next_pos < row:
                        c = "╱"
                    elif next_pos > row:
                        c = "╲"
                    else:
                        c = "─"
                label_str += c
            elif i < len(values) - 1:
                next_pos = int((mx - values[i + 1]) / rng * height)
                curr_pos = int((mx - v) / rng * height)
                if (curr_pos < row < next_pos) or (next_pos < row < curr_pos):
                    label_str += "│"
                else:
                    label_str += " "
            else:
                label_str += " "
        lines.append(label_str)

    if show_values:
        lines.append(f"  Min: {mn:.2f}  Max: {mx:.2f}  Last: {data[-1]:.2f}")

    return "\n".join(lines)


def render_rsi_chart(rsi_values: List[Optional[float]], width: int = 50) -> str:
    """Render RSI indicator with overbought/oversold levels."""
    valid = [v for v in rsi_values if v is not None]
    if not valid:
        return "[yellow]No RSI data[/yellow]"

    chart = []
    n = len(rsi_values)
    chart_w = width - 10

    if n > chart_w:
        step = n / chart_w
        indices = [min(int(i * step), n - 1) for i in range(chart_w)]
    else:
        indices = list(range(n))

    for row in range(8):
        level = 100 - (row / 7) * 100  # 100 down to 0

        # Label
        if row == 0:
            label = f"  {'OVB':>6} "
        elif row == 2:
            label = f"  {70:>6.0f} "
        elif row == 4:
            label = f"  {50:>6.0f} "
        elif row == 6:
            label = f"  {30:>6.0f} "
        elif row == 7:
            label = f"  {'OVS':>6} "
        else:
            label = " " * 9

        for i in indices:
            v = rsi_values[i]
            if v is None:
                label += " "
                continue

            v_pos = int((100 - v) / 100 * 7)
            if v_pos == row:
                if v > 70:
                    label += "\033[31m●\033[0m"  # Red for overbought
                elif v < 30:
                    label += "\033[32m●\033[0m"  # Green for oversold
                else:
                    label += "\033[33m●\033[0m"  # Yellow for normal
            elif row == 2 and level >= 70:
                label += "\033[90m─\033[0m"
            elif row == 6 and level <= 30:
                label += "\033[90m─\033[0m"
            else:
                label += " "
        chart.append(label)

    return "\n".join(chart)


def render_summary_table(quotes: List[Dict]) -> str:
    """Render a summary table of quotes using Rich."""
    from rich.table import Table
    from rich.console import Console
    from rich import box
    from io import StringIO

    table = Table(box=box.SIMPLE_HEAVY, header_style="bold cyan")
    table.add_column("Symbol", style="bold")
    table.add_column("Price", justify="right")
    table.add_column("Change", justify="right")
    table.add_column("Change%", justify="right")
    table.add_column("Volume", justify="right")
    table.add_column("Mkt Cap", justify="right")

    for q in quotes:
        if "error" in q:
            table.add_row(q.get("symbol", "?"), "[red]Error[/red]", "", "", "", "")
            continue

        change = q.get("change", 0)
        is_up = change >= 0
        change_str = f"[green]{change:+.2f}[/green]" if is_up else f"[red]{change:+.2f}[/red]"
        change_pct = q.get("change_percent", 0)
        pct_str = f"[green]{change_pct:+.2f}%[/green]" if is_up else f"[red]{change_pct:+.2f}%[/red]"

        volume = q.get("volume", 0)
        vol_str = f"{volume:,}" if volume else "-"

        mcap = q.get("market_cap", 0)
        if mcap >= 1e12:
            mcap_str = f"${mcap/1e12:.2f}T"
        elif mcap >= 1e9:
            mcap_str = f"${mcap/1e9:.2f}B"
        elif mcap >= 1e6:
            mcap_str = f"${mcap/1e6:.2f}M"
        else:
            mcap_str = f"${mcap:,.0f}" if mcap else "-"

        table.add_row(
            q.get("symbol", ""),
            f"${q.get('price', 0):.2f}",
            change_str,
            pct_str,
            vol_str,
            mcap_str,
        )

    console = Console(file=StringIO(), width=100)
    console.print(table)
    return console.file.getvalue()