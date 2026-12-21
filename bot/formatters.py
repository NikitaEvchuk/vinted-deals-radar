from bot.models import Deal


def format_deal(deal: Deal) -> str:
    size = deal.size_norm or "N/A"
    condition = deal.condition or "N/A"
    defect = deal.defect_level or "unknown"

    return (
        f"🏷 <b>{deal.title}</b>\n\n"
        f"• <b>Brand:</b> {deal.brand}\n"
        f"• <b>Size:</b> {size}\n"
        f"• <b>Condition:</b> {condition} (defect: {defect})\n"
        f"• <b>Price:</b> {deal.price_pln} PLN "
        f"(market ~{deal.median_price_pln} PLN, save <b>-{deal.discount_pct}%</b>)\n"
        f"• <b>Deal Score:</b> {deal.deal_score}"
    )