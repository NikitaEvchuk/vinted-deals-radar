import asyncio
import logging
import os

from aiogram import Bot, Dispatcher, F, types
from aiogram.filters import CommandStart
from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup
from dotenv import load_dotenv

from bot.db import get_best_deals

# Load BOT_TOKEN from .env file
load_dotenv()
BOT_TOKEN = os.getenv("BOT_TOKEN")

if not BOT_TOKEN:
    raise RuntimeError("BOT_TOKEN is not set in .env file")

bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()


def get_main_menu() -> InlineKeyboardMarkup:
    """Build main menu inline keyboard."""
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(text="🔥 Show Best Deals", callback_data="show_deals")]
        ]
    )


def format_deal_card(deal: dict) -> tuple[str, InlineKeyboardMarkup]:
    """Format deal card message and Vinted URL button."""
    size = deal.get("size_norm") or "N/A"
    condition = deal.get("condition") or "N/A"
    defect = deal.get("defect_level") or "unknown"

    text = (
        f"🏷 <b>{deal['title']}</b>\n\n"
        f"• <b>Brand:</b> {deal['brand']}\n"
        f"• <b>Size:</b> {size}\n"
        f"• <b>Condition:</b> {condition} (defect: {defect})\n"
        f"• <b>Price:</b> {deal['price_pln']} PLN "
        f"(market ~{deal['median_price_pln']} PLN, save <b>-{deal['discount_pct']}%</b>)\n"
        f"• <b>Deal Score:</b> {deal['deal_score']}"
    )
    keyboard = InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(text="🔗 Open on Vinted", url=deal["item_url"])]
        ]
    )
    return text, keyboard


@dp.message(CommandStart())
async def cmd_start(message: types.Message) -> None:
    """Handle /start command."""
    await message.answer(
        "Hi! I am <b>Vinted Deals Radar</b>.\n"
        "Press the button below to view the latest deals:",
        parse_mode="HTML",
        reply_markup=get_main_menu(),
    )


@dp.callback_query(F.data == "show_deals")
async def on_show_deals(callback: types.CallbackQuery) -> None:
    """Handle Show Best Deals button click."""
    await callback.answer()
    deals = await get_best_deals()

    for deal in deals:
        text, keyboard = format_deal_card(deal)
        await callback.message.answer(
            text,
            parse_mode="HTML",
            reply_markup=keyboard,
            disable_web_page_preview=True,
        )


async def main() -> None:
    logging.basicConfig(level=logging.INFO)
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())