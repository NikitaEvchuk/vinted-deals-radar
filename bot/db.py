from typing import Any

# Mock data simulating rows from the gold.best_deals table
MOCK_DEALS: list[dict[str, Any]] = [
    {
        "item_id": 101,
        "title": "Nike Vintage Windbreaker Jacket",
        "brand": "Nike",
        "size": "L",
        "condition": "Very good",
        "price": 24.0,
        "benchmark_price": 55.0,
        "discount_pct": 56,
        "currency": "EUR",
        "url": "https://www.vinted.com/items/101-nike-windbreaker",
    },
    {
        "item_id": 102,
        "title": "Salomon XT-6 Gore-Tex Sneakers",
        "brand": "Salomon",
        "size": "43",
        "condition": "New with tags",
        "price": 65.0,
        "benchmark_price": 130.0,
        "discount_pct": 50,
        "currency": "EUR",
        "url": "https://www.vinted.com/items/102-salomon-xt6",
    },
    {
        "item_id": 103,
        "title": "Carhartt WIP Chase Hoodie",
        "brand": "Carhartt WIP",
        "size": "M",
        "condition": "Good",
        "price": 28.0,
        "benchmark_price": 60.0,
        "discount_pct": 53,
        "currency": "EUR",
        "url": "https://www.vinted.com/items/103-carhartt-hoodie",
    },
]


async def get_best_deals(limit: int = 3) -> list[dict[str, Any]]:
    """Return mock deals (later replaced with a SELECT query from gold.best_deals)."""
    return MOCK_DEALS[:limit]