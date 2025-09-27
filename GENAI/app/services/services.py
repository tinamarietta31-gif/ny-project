from app.models.models import Item

def calculate_total_price(item: Item) -> float:
    """Calculates the total price of an item including tax."""
    if item.tax:
        return item.price * (1 + item.tax)
    return item.price