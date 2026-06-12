import click

def validate_price(ctx, param, value):
    if value is not None and value <= 0:
        raise click.BadParameter("Price must be greater than 0.")
    return value

def validate_quantity(ctx, param, value):
    if value <= 0:
        raise click.BadParameter("Quantity must be greater than 0.")
    return value

def validate_order_requirements(order_type, price, stop_price):
    if order_type == 'LIMIT' and price is None:
        raise ValueError("LIMIT orders require a '--price' argument.")
    if order_type == 'STOP_MARKET' and stop_price is None:
        raise ValueError("STOP_MARKET orders require a '--stop-price' argument.")
