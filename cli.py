import click
from dotenv import load_dotenv
from bot.client import get_binance_client
from bot.orders import place_futures_order
from bot.validators import validate_price, validate_quantity

load_dotenv()

@click.command()
@click.option('--symbol', required=True, help='Trading pair symbol (e.g., BTCUSDT)')
@click.option('--side', required=True, type=click.Choice(['BUY', 'SELL'], case_sensitive=False), help='Order side')
@click.option('--type', 'order_type', required=True, type=click.Choice(['MARKET', 'LIMIT', 'STOP_MARKET'], case_sensitive=False), help='Order type')
@click.option('--qty', required=True, type=float, callback=validate_quantity, help='Quantity to trade')
@click.option('--price', type=float, callback=validate_price, help='Price (Required for LIMIT orders)')
@click.option('--stop-price', type=float, callback=validate_price, help='Stop Price (Required for STOP_MARKET orders)')
def main(symbol, side, order_type, qty, price, stop_price):
    """Binance Futures Testnet Trading Bot."""
    click.secho(f"--- Starting Trading Bot ---", fg='cyan', bold=True)
    
    try:
        client = get_binance_client()
        place_futures_order(
            client=client,
            symbol=symbol,
            side=side,
            order_type=order_type,
            quantity=qty,
            price=price,
            stop_price=stop_price
        )
    except Exception as e:
        click.secho(f"Bot exited with error: {e}", fg='red')

if __name__ == '__main__':
    main()
