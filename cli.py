import typer
from typing import Optional
from rich.console import Console
from rich.table import Table
from bot.orders import place_order
from bot.logging_config import setup_logger

app = typer.Typer(help="Binance Futures Demo Trading Bot")
console = Console()
logger = setup_logger()

@app.command()
def order(
    symbol: str = typer.Option(..., help="Trading pair e.g. BTCUSDT"),
    side: str = typer.Option(..., help="BUY or SELL"),
    order_type: str = typer.Option(..., "--type", help="MARKET or LIMIT"),
    quantity: float = typer.Option(..., help="Order quantity"),
    price: Optional[float] = typer.Option(None, help="Price (LIMIT orders only)"),
):
    """Place a Market or Limit order on Binance Futures Demo."""

    console.print(f"\n[bold cyan]📋 Order Request Summary[/bold cyan]")
    console.print(f"  Symbol   : [yellow]{symbol.upper()}[/yellow]")
    console.print(f"  Side     : [green]{side.upper()}[/green]")
    console.print(f"  Type     : {order_type.upper()}")
    console.print(f"  Quantity : {quantity}")
    if price:
        console.print(f"  Price    : {price}")

    try:
        result = place_order(symbol, side, order_type, quantity, price)

        console.print(f"\n[bold green]✅ Order Placed Successfully![/bold green]")

        table = Table(title="Order Response")
        table.add_column("Field", style="cyan")
        table.add_column("Value", style="white")

        for field in ["orderId", "symbol", "status", "side", "type",
                      "origQty", "executedQty", "avgPrice"]:
            if field in result:
                table.add_row(field, str(result[field]))

        console.print(table)

    except ValueError as e:
        logger.error(f"Validation error: {e}")
        console.print(f"[bold red]❌ Validation Error:[/bold red] {e}")
        raise typer.Exit(code=1)

    except Exception as e:
        logger.error(f"Order failed: {e}")
        console.print(f"[bold red]❌ Order Failed:[/bold red] {e}")
        raise typer.Exit(code=1)

if __name__ == "__main__":
    app()