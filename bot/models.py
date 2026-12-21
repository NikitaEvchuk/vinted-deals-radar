from dataclasses import dataclass
from datetime import datetime
from decimal import Decimal


@dataclass
class Deal:
    item_id: int
    title: str
    category: str
    brand: str
    size_norm: str | None
    condition: str | None
    price_pln: Decimal
    total_item_price_pln: Decimal
    median_price_pln: Decimal
    discount_pct: Decimal
    deal_score: Decimal
    favourite_count: int
    defect_level: str | None
    real_fit: str | None
    style_tag: str | None
    item_url: str
    photo_url: str | None = None
    listed_at: datetime | None = None
    refreshed_at: datetime | None = None