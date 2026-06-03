"""
Main CLI entry point for MarketLens-CLI.
"""

import sys
import time
from typing import List, Optional

import click

from . import __version__
from .fetcher import (
    get_realtime_quote,
    get_batch_quotes,
    get_historical_data,
    get_market_indices,
    get_crypto_quote,
    search_symbols,
    validate_symbol,
)
from .chart import (
    render_ohlc_chart,
    render_rsi_chart,
    render_summary_table,
)
from .indicators import rsi, macd, sma, ema, bollinger_bands
from .display import (
    clear_screen,
    print_header,
    print_quote_panel,
    print_watchlist,
    print_indices_panel,
    print_help,
    export_data,
    console,
)


DEFAULT_WATCHLIST = ["AAPL", "GOOGL", "MSFT", "AMZN", "TSLA"]


def _get_symbol(symbol: str) -> str:
    """Auto-detect and normalize symbol."""
    symbol = symbol.upper().strip()
    crypto_keywords = {"BTC", "ETH", "SOL", "XRP", "ADA", "DOGE", "DOT", "AVAX", "LINK", "MATIC"}
    if symbol in crypto_keywords:
        return f"{symbol}-USD"
    return symbol


@click.group(invoke_without_command=True)
@click.pass_context
@click.version_option(version=__version__, prog_name="MarketLens-CLI")
def cli(ctx):
    """📊 MarketLens-CLI - Terminal Stock Market Dashboard

    A lightweight, beautiful terminal-based stock/crypto market analysis tool.
    """
    if ctx.invoked_subcommand is None:
        # Default: show help
        print_header()
        print_help()


@cli.command()
@click.argument("symbol")
@click.option("--export", "-e", type=click.Choice(["json", "csv"]), help="Export data format")
def quote(symbol, export):
    """Get real-time quote for a stock/crypto symbol."""
    print_header()

    sym = _get_symbol(symbol)
    with console.status(f"[bold cyan]Fetching {sym}...[/bold cyan]"):
        q = get_realtime_quote(sym)

    if q and "error" not in q:
        print_quote_panel(q)
        if export:
            path = export_data(q, export)
            console.print(f"[green]✓ Data exported to {path}[/green]")
    else:
        error_msg = q.get("error", "Unknown error") if q else "Could not fetch data"
        console.print(f"[bold red]✗ Error: {error_msg}[/bold red]")
        console.print("[yellow]Tip: Try 'marketlens search <query>' to find the symbol[/yellow]")


@cli.command()
@click.argument("symbols", required=False)
@click.option("--export", "-e", type=click.Choice(["json", "csv"]), help="Export data format")
def watch(symbols, export):
    """Display watchlist with real-time prices.

    Provide comma-separated symbols or use default watchlist.
    """
    print_header()

    if symbols:
        sym_list = [s.strip().upper() for s in symbols.split(",")]
    else:
        sym_list = DEFAULT_WATCHLIST

    sym_list = [_get_symbol(s) for s in sym_list]

    with console.status(f"[bold cyan]Fetching {len(sym_list)} symbols...[/bold cyan]"):
        quotes = get_batch_quotes(sym_list)

    print_watchlist(quotes)

    if export:
        path = export_data(quotes, export)
        console.print(f"[green]✓ Data exported to {path}[/green]")


@cli.command()
@click.argument("symbol")
@click.option("--period", "-p", default="1mo",
              type=click.Choice(["5d", "1mo", "3mo", "6mo", "1y", "2y", "5y"]),
              help="Chart time period")
@click.option("--interval", "-i", default="1d",
              type=click.Choice(["1d", "5d", "1wk", "1mo"]),
              help="Chart interval")
@click.option("--width", "-w", default=70, type=int, help="Chart width")
@click.option("--height", default=18, type=int, help="Chart height")
@click.option("--export", "-e", type=click.Choice(["json", "csv"]), help="Export data format")
def chart(symbol, period, interval, width, height, export):
    """Display price chart with technical indicators."""
    print_header()

    sym = _get_symbol(symbol)
    with console.status(f"[bold cyan]Loading {sym} chart ({period})...[/bold cyan]"):
        hist = get_historical_data(sym, period, interval)

    if not hist:
        console.print(f"[bold red]✗ Could not load chart data for {sym}[/bold red]")
        return

    console.print(f"[bold]{sym}[/bold] - {period} chart ({interval} intervals)")
    console.print("━" * width)

    # Price chart
    chart_str = render_ohlc_chart(hist, width=width, height=height)
    console.print(chart_str)

    # Technical indicators section
    closes = hist["close"]

    # Moving averages
    sma20 = sma(closes, 20)
    sma50 = sma(closes, 50) if len(closes) > 50 else None

    latest_price = closes[-1] if closes else 0
    latest_sma20 = sma20[-1] if sma20[-1] is not None else 0
    latest_sma50 = sma50[-1] if sma50 and sma50[-1] is not None else 0

    console.print(f"\n[bold]📈 Technical Indicators[/bold]")

    if latest_sma20:
        trend20 = "📈 Above" if latest_price > latest_sma20 else "📉 Below"
        console.print(f"  SMA(20): ${latest_sma20:.2f} ({trend20} SMA20)")

    if latest_sma50:
        trend50 = "📈 Above" if latest_price > latest_sma50 else "📉 Below"
        console.print(f"  SMA(50): ${latest_sma50:.2f} ({trend50} SMA50)")

    # RSI
    rsi_values = rsi(closes, 14)
    latest_rsi = rsi_values[-1] if rsi_values[-1] is not None else 50
    rsi_status = "🟢 Oversold" if latest_rsi < 30 else ("🔴 Overbought" if latest_rsi > 70 else "⚪ Neutral")
    console.print(f"  RSI(14): {latest_rsi:.1f} ({rsi_status})")

    # RSI Chart
    console.print(f"\n[bold]RSI Chart:[/bold]")
    console.print(render_rsi_chart(rsi_values, width=width))

    # MACD
    macd_data = macd(closes)
    latest_macd = macd_data["macd"][-1] if macd_data["macd"][-1] is not None else 0
    latest_signal = macd_data["signal"][-1] if macd_data["signal"][-1] is not None else 0
    macd_cross = "📈 Bullish" if latest_macd > latest_signal else "📉 Bearish"
    console.print(f"  MACD: {latest_macd:.3f} | Signal: {latest_signal:.3f} ({macd_cross})")

    # Bollinger Bands
    bb = bollinger_bands(closes)
    bb_upper = bb["upper"][-1] if bb["upper"][-1] is not None else 0
    bb_lower = bb["lower"][-1] if bb["lower"][-1] is not None else 0
    bb_mid = bb["middle"][-1] if bb["middle"][-1] is not None else 0
    console.print(f"  Bollinger: Upper ${bb_upper:.2f} | Mid ${bb_mid:.2f} | Lower ${bb_lower:.2f}")

    # Volatility check
    bb_width_pct = ((bb_upper - bb_lower) / bb_mid * 100) if bb_mid else 0
    if bb_width_pct < 5:
        console.print(f"  ⚡ Bollinger Squeeze detected! (Width: {bb_width_pct:.1f}%) - Possible breakout incoming")

    # Summary stats
    changes = [closes[i] - closes[i-1] for i in range(1, len(closes))]
    gain_days = sum(1 for c in changes if c > 0)
    loss_days = sum(1 for c in changes if c < 0)
    total_days = len(changes)

    console.print(f"\n[bold]📊 Period Summary:[/bold]")
    console.print(f"  Start: ${closes[0]:.2f} → End: ${closes[-1]:.2f}")
    pct_change = ((closes[-1] - closes[0]) / closes[0]) * 100
    color = "green" if pct_change >= 0 else "red"
    console.print(f"  Period Return: [{color}]{pct_change:+.2f}%[/{color}]")
    console.print(f"  High: ${max(closes):.2f} | Low: ${min(closes):.2f}")
    console.print(f"  Green Days: {gain_days}/{total_days} ({gain_days/total_days*100:.0f}%)")
    console.print(f"  Red Days: {loss_days}/{total_days} ({loss_days/total_days*100:.0f}%)")

    if export:
        path = export_data(hist, export)
        console.print(f"[green]✓ Data exported to {path}[/green]")


@cli.command()
def indices():
    """Display major market indices."""
    print_header()

    with console.status("[bold cyan]Fetching market indices...[/bold cyan]"):
        idx_data = get_market_indices()

    if idx_data:
        print_indices_panel(idx_data)
    else:
        console.print("[bold red]✗ Could not fetch market indices[/bold red]")


@cli.command()
@click.argument("query")
def search(query):
    """Search for stock/crypto symbols."""
    print_header()

    with console.status(f"[bold cyan]Searching for '{query}'...[/bold cyan]"):
        results = search_symbols(query)

    if results:
        console.print(f"[bold]Found {len(results)} result(s) for '{query}':[/bold]\n")
        from rich.table import Table
        from rich import box

        table = Table(box=box.SIMPLE_HEAVY, header_style="bold cyan")
        table.add_column("Symbol", style="bold")
        table.add_column("Name")
        table.add_column("Exchange")
        table.add_column("Type")

        for r in results:
            table.add_row(
                r.get("symbol", ""),
                r.get("name", ""),
                r.get("exchange", ""),
                r.get("type", ""),
            )
        console.print(table)
    else:
        console.print(f"[yellow]No results found for '{query}'[/yellow]")
        console.print("Tip: Try different symbol or use full company name")


@cli.command()
@click.argument("symbols", required=False)
@click.option("--export", "-e", type=click.Choice(["json", "csv"]), help="Export data format")
def crypto(symbols, export):
    """Display cryptocurrency prices.

    Common: BTC, ETH, SOL, XRP, ADA, DOGE
    """
    print_header()

    if symbols:
        sym_list = [s.strip().upper() for s in symbols.split(",")]
    else:
        sym_list = ["BTC", "ETH", "SOL", "XRP", "ADA", "DOGE"]

    with console.status(f"[bold cyan]Fetching crypto prices...[/bold cyan]"):
        quotes = []
        for sym in sym_list:
            q = get_crypto_quote(sym)
            if q:
                quotes.append(q)
            time.sleep(0.15)

    print_watchlist(quotes)

    if export:
        path = export_data(quotes, export)
        console.print(f"[green]✓ Data exported to {path}[/green]")


@cli.command()
@click.option("--period", "-p", default="1mo",
              type=click.Choice(["1d", "5d", "1mo", "3mo", "6mo", "1y"]))
@click.option("--refresh", "-r", default=30, type=int, help="Refresh interval in seconds")
@click.option("--width", default=80, type=int, help="Dashboard width")
def dashboard(period, refresh, width):
    """Launch interactive real-time dashboard."""
    clear_screen()
    print_header()
    console.print("[bold green]📊 Interactive Dashboard Mode[/bold green]")
    console.print(f"[dim]Refreshing every {refresh}s | Press Ctrl+C to exit[/dim]\n")

    try:
        while True:
            with console.status("[bold cyan]Updating market data...[/bold cyan]"):
                # Fetch data
                idx_data = get_market_indices()
                watch_quotes = get_batch_quotes(DEFAULT_WATCHLIST)

            # Display
            print_indices_panel(idx_data)
            console.print()
            print_watchlist(watch_quotes)
            console.print(f"\n[dim]Last updated: {time.strftime('%H:%M:%S')} | Next refresh in {refresh}s[/dim]")

            time.sleep(refresh)
            clear_screen()
            print_header()

    except KeyboardInterrupt:
        console.print("\n[bold yellow]Dashboard closed[/bold yellow]")


@cli.command()
@click.argument("symbol")
@click.option("--period", "-p", default="1mo",
              type=click.Choice(["5d", "1mo", "3mo", "6mo", "1y"]))
def analyze(symbol, period):
    """Deep analysis of a stock with all indicators."""
    print_header()
    sym = _get_symbol(symbol)

    with console.status(f"[bold cyan]Analyzing {sym}...[/bold cyan]"):
        hist = get_historical_data(sym, period)

    if not hist:
        console.print(f"[bold red]✗ Could not load data for {sym}[/bold red]")
        return

    closes = hist["close"]
    highs = hist.get("high", closes)
    lows = hist.get("low", closes)
    volumes = hist.get("volume", [])

    console.print(Panel(f"[bold]{sym} - Comprehensive Analysis[/bold]", style="cyan"))

    # Price action
    console.print(f"\n[bold]📊 Price Action:[/bold]")
    console.print(f"  Current: ${closes[-1]:.2f}")
    console.print(f"  Range: ${min(closes):.2f} - ${max(closes):.2f}")
    console.print(f"  Volatility: {(max(closes)-min(closes))/min(closes)*100:.1f}%")

    # Moving averages
    for period_len, name in [(20, "SMA20"), (50, "SMA50"), (200, "SMA200")]:
        if len(closes) >= period_len:
            ma = sma(closes, period_len)
            val = ma[-1] if ma[-1] is not None else 0
            diff = ((closes[-1] - val) / val) * 100 if val else 0
            marker = "✅" if closes[-1] > val else "❌"
            console.print(f"  {name}: ${val:.2f} ({marker} Price is {'above' if closes[-1] > val else 'below'} by {abs(diff):.1f}%)")

    # RSI analysis
    rsi_vals = rsi(closes)
    latest_rsi = rsi_vals[-1] if rsi_vals[-1] is not None else 50
    console.print(f"\n[bold]📈 RSI Analysis:[/bold]")
    console.print(f"  Current RSI: {latest_rsi:.1f}")
    if latest_rsi < 30:
        console.print(f"  🟢 Oversold - Potential buy opportunity")
    elif latest_rsi > 70:
        console.print(f"  🔴 Overbought - Consider taking profits")
    else:
        console.print(f"  ⚪ Neutral zone")

    # MACD analysis
    macd_data = macd(closes)
    hist_vals = [h for h in macd_data["histogram"] if h is not None]
    if hist_vals:
        curr_hist = hist_vals[-1]
        prev_hist = hist_vals[-2] if len(hist_vals) > 1 else 0
        console.print(f"\n[bold]📉 MACD Analysis:[/bold]")
        console.print(f"  MACD Histogram: {curr_hist:.3f}")
        if curr_hist > 0 and prev_hist < 0:
            console.print(f"  🟢 Bullish crossover detected!")
        elif curr_hist < 0 and prev_hist > 0:
            console.print(f"  🔴 Bearish crossover detected!")
        elif curr_hist > prev_hist:
            console.print(f"  📈 Momentum increasing")
        else:
            console.print(f"  📉 Momentum decreasing")

    # Bollinger Bands analysis
    bb = bollinger_bands(closes)
    bb_u = bb["upper"][-1] if bb["upper"][-1] is not None else 0
    bb_l = bb["lower"][-1] if bb["lower"][-1] is not None else 0
    bb_m = bb["middle"][-1] if bb["middle"][-1] is not None else 0
    console.print(f"\n[bold]📐 Bollinger Bands:[/bold]")
    if closes[-1] > bb_u:
        console.print(f"  🔴 Price above upper band - Overextended")
    elif closes[-1] < bb_l:
        console.print(f"  🟢 Price below lower band - Oversold")
    else:
        console.print(f"  ⚪ Price within bands - Normal range")

    # Volume analysis
    if volumes:
        avg_vol = sum(volumes) / len(volumes)
        last_vol = volumes[-1]
        vol_ratio = last_vol / avg_vol if avg_vol else 1
        console.print(f"\n[bold]📊 Volume Analysis:[/bold]")
        console.print(f"  Avg Volume: {avg_vol:,.0f}")
        console.print(f"  Last Volume: {last_vol:,.0f} ({vol_ratio:.1f}x average)")

    # Summary
    signals_bullish = 0
    signals_bearish = 0

    if latest_rsi < 30: signals_bullish += 1
    if latest_rsi > 70: signals_bearish += 1
    if closes[-1] > sma(closes, 20)[-1]: signals_bullish += 1
    else: signals_bearish += 1
    if len(closes) >= 50 and closes[-1] > sma(closes, 50)[-1]: signals_bullish += 1
    elif len(closes) >= 50: signals_bearish += 1

    console.print(f"\n[bold]🎯 Signal Summary:[/bold]")
    console.print(f"  Bullish: {signals_bullish}  |  Bearish: {signals_bearish}")
    if signals_bullish > signals_bearish:
        console.print(f"  🟢 [bold green]OVERALL: BULLISH[/bold green]")
    elif signals_bearish > signals_bullish:
        console.print(f"  🔴 [bold red]OVERALL: BEARISH[/bold red]")
    else:
        console.print(f"  🟡 [bold yellow]OVERALL: NEUTRAL[/bold yellow]")

    console.print(f"\n[dim]⚠ This is not financial advice. Do your own research.[/dim]")


def main():
    """Entry point for the CLI."""
    cli()