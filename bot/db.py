import os
from datetime import datetime, timezone
from decimal import Decimal
from typing import Any

# Mock data matching the exact schema of gold.best_deals
MOCK_DEALS: list[dict[str, Any]] = [
    {
        "item_id": 1001,
        "title": "Nike Air Max Plus TN Black",
        "category": "Shoes",
        "brand": "Nike",
        "size_norm": "43",
        "condition": "Very good",
        "price_pln": Decimal("240.00"),
        "total_item_price_pln": Decimal("265.00"),
        "median_price_pln": Decimal("380.00"),
        "discount_pct": Decimal("36.84"),
        "deal_score": Decimal("92.50"),
        "favourite_count": 14,
        "defect_level": "none",
        "real_fit": "true_to_size",
        "style_tag": "streetwear",
        "item_url": "https://www.vinted.pl/items/1001",
        "photo_url": None,
        "listed_at": datetime.now(timezone.utc),
        "refreshed_at": datetime.now(timezone.utc),
    },
    {
        "item_id": 1002,
        "title": "Salomon XT-6 Gore-Tex",
        "category": "Shoes",
        "brand": "Salomon",
        "size_norm": "42.5",
        "condition": "New without tags",
        "price_pln": Decimal("490.00"),
        "total_item_price_pln": Decimal("520.00"),
        "median_price_pln": Decimal("750.00"),
        "discount_pct": Decimal("34.67"),
        "deal_score": Decimal("89.10"),
        "favourite_count": 27,
        "defect_level": "none",
        "real_fit": "runs_small",
        "style_tag": "gorpcore",
        "item_url": "https://www.vinted.pl/items/1002",
        "photo_url": None,
        "listed_at": datetime.now(timezone.utc),
        "refreshed_at": datetime.now(timezone.utc),
    },
    {
        "item_id": 1003,
        "title": "Carhartt WIP Detroit Jacket",
        "category": "Outerwear",
        "brand": "Carhartt WIP",
        "size_norm": "XL",
        "condition": "Good",
        "price_pln": Decimal("310.00"),
        "total_item_price_pln": Decimal("335.00"),
        "median_price_pln": Decimal("480.00"),
        "discount_pct": Decimal("35.42"),
        "deal_score": Decimal("85.40"),
        "favourite_count": 9,
        "defect_level": "minor",
        "real_fit": "boxy",
        "style_tag": "workwear",
        "item_url": "https://www.vinted.pl/items/1003",
        "photo_url": None,
        "listed_at": datetime.now(timezone.utc),
        "refreshed_at": datetime.now(timezone.utc),
    },
]


async def get_best_deals(limit: int = 5) -> list[dict[str, Any]]:
    """Return top deals sorted by deal_score descending."""
    # TODO: Uncomment when gold.best_deals is ready in Supabase
    # database_url = os.getenv("DATABASE_URL")
    # if database_url:
    #     import psycopg
    #     from psycopg.rows import dict_row
    #
    #     query = """
    #         SELECT *
    #         FROM gold.best_deals
    #         ORDER BY deal_score DESC
    #         LIMIT %s
    #     """
    #     async with await psycopg.AsyncConnection.connect(
    #         database_url, row_factory=dict_row
    #     ) as conn:
    #         async with conn.cursor() as cur:
    #             await cur.execute(query, (limit,))
    #             return await cur.fetchall()

    return MOCK_DEALS[:limit]