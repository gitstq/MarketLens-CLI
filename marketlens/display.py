"""
Display utilities for MarketLens-CLI.
"""

import os
import json
from datetime import datetime
from typing import Dict, List, Optional

from rich.console import Console
from rich.table import Table
from rich.panel import Panel
from rich.layout import Layout
from rich.live import Live
from rich.text import Text
from rich import box
from rich.style import Style


console = Console()


def clear_screen():
    """Clear terminal screen."""
    os.system("cls" if os.name == "nt" else "clear")


def print_header():
    """Print the MarketLens header."""
    header = """
╔══════════════════════════════════════════════════════════════╗
║                     📊 MarketLens-CLI                        ║
║           Terminal Stock Market Dashboard v1.0.0             ║
╚══════════════════════════════════════════════════════════════╝
"""
    console.print(header, style="bold cyan")


def print_quote_panel(quote: Dict) -> None:
    """Print a single quote in a panel."""
    if "error" in quote:
        console.print(f"[bold red]{quote['symbol']}: Error - {quote['error']}[/bold red]")
        return

    change = quote.get("change", 0)
    is_up = change >= 0
    color = "green" if is_up else "red"
    arrow = "▲" if is_up else "▼"

    panel = Panel(
        f"""[bold]{quote.get('symbol')}[/bold] - {quote.get('name', '')}
{quote.get('currency', 'USD')} [bold]{quote.get('price', 0):.2f}[/bold]
[{color}]{arrow} {change:+.2f} ({quote.get('change_percent', 0):+.2f}%)[/{color}]

[dim]Open:[/dim] {quote.get('open', 0):.2f}    [dim]High:[/dim] {quote.get('day_high', 0):.2f}    [dim]Low:[/dim] {quote.get('day_low', 0):.2f}
[dim]Prev Close:[/dim] {quote.get('previous_close', 0):.2f}
[dim]Volume:[/dim] {quote.get('volume', 0):,}
[dim]52W High:[/dim] {quote.get('52w_high', 0):.2f}    [dim]52W Low:[/dim] {quote.get('52w_low', 0):.2f}
[dim]P/E:[/dim] {quote.get('pe_ratio', 0):.2f}    [dim]Div Yield:[/dim] {quote.get('dividend_yield', 0)*100 if quote.get('dividend_yield') else 0:.2f}%""",
        title=f"[bold]{quote.get('symbol')}[/bold]",
        border_style=color,
        width=70,
    )
    console.print(panel)


def print_watchlist(quotes: List[Dict]) -> None:
    """Print watchlist in a table."""
    table = Table(
        title="📋 Watchlist",
        box=box.SIMPLE_HEAVY,
        header_style="bold cyan",
        title_style="bold",
    )
    table.add_column("Symbol", style="bold")
    table.add_column("Price", justify="right")
    table.add_column("Change", justify="right")
    table.add_column("Change%", justify="right")
    table.add_column("Volume", justify="right")

    for q in quotes:
        if "error" in q:
            continue
        change = q.get("change", 0)
        is_up = change >= 0
        color = "green" if is_up else "red"
        arrow = "▲" if is_up else "▼"

        table.add_row(
            q.get("symbol", ""),
            f"${q.get('price', 0):.2f}",
            f"[{color}]{arrow}{change:+.2f}[/{color}]",
            f"[{color}]{q.get('change_percent', 0):+.2f}%[/{color}]",
            f"{q.get('volume', 0):,}",
        )

    console.print(table)


def print_indices_panel(indices: List[Dict]) -> None:
    """Print market indices."""
    table = Table(
        title="🌍 Market Indices",
        box=box.SIMPLE_HEAVY,
        header_style="bold yellow",
        title_style="bold",
    )
    table.add_column("Index", style="bold")
    table.add_column("Price", justify="right")
    table.add_column("Change", justify="right")
    table.add_column("Change%", justify="right")

    for idx in indices:
        if "error" in idx:
            continue
        change = idx.get("change", 0)
        is_up = change >= 0
        color = "green" if is_up else "red"
        arrow = "▲" if is_up else "▼"

        name_map = {"^GSPC": "S&P 500", "^DJI": "Dow Jones", "^IXIC": "NASDAQ",
                     "^FTSE": "FTSE 100", "^N225": "Nikkei 225", "000300.SS": "CSI 300"}

        display_name = name_map.get(idx.get("symbol", ""), idx.get("symbol", ""))

        table.add_row(
            display_name,
            f"{idx.get('price', 0):,.2f}",
            f"[{color}]{arrow}{change:+.2f}[/{color}]",
            f"[{color}]{idx.get('change_percent', 0):+.2f}%[/{color}]",
        )

    console.print(table)


def print_help() -> None:
    """Print help information."""
    help_text = """
[bold cyan]MarketLens-CLI Commands[/bold cyan]
═══════════════════════════════════════

[bold]Basic Usage:[/bold]
  marketlens <symbol>              Show quote for a symbol
  marketlens watch <sym1,sym2,...> Show watchlist
  marketlens chart <symbol>        Show price chart
  marketlens indices                Show market indices
  marketlens search <query>        Search symbols
  marketlens portfolio              Show portfolio
  marketlens config                  Configure settings

[bold]Options:[/bold]
  --period <1d/5d/1mo/3mo/6mo/1y>  Chart time period (default: 1mo)
  --interval <1m/5m/15m/1h/1d>     Chart interval (default: 1d)
  --watchlist <sym1,sym2,...>       Set default watchlist
  --dashboard                       Launch interactive dashboard
  --export <csv/json>               Export data

[bold]Examples:[/bold]
  marketlens AAPL                   Show Apple quote
  marketlens chart AAPL --period 1y  Show 1-year chart
  marketlens watch AAPL,GOOG,MSFT   Show watchlist
  marketlens dashboard               Launch TUI dashboard
  marketlens crypto BTC              Show Bitcoin price

[dim]Use ↑↓ arrows or type commands to navigate in dashboard mode[/dim]
"""
    console.print(help_text)


def export_data(data: any, fmt: str, output_path: Optional[str] = None) -> str:
    """Export data to CSV or JSON."""
    if not output_path:
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        output_path = f"marketlens_export_{timestamp}.{fmt}"

    if fmt == "json":
        with open(output_path, "w") as f:
            json.dump(data, f, indent=2, default=str)
    elif fmt == "csv":
        import csv
        with open(output_path, "w", newline="") as f:
            if isinstance(data, list) and data:
                writer = csv.DictWriter(f, fieldnames=data[0].keys())
                writer.writeheader()
                writer.writerows(data)
            elif isinstance(data, dict):
                writer = csv.writer(f)
                for key, val in data.items():
                    writer.writerow([key, val])

    return output_path