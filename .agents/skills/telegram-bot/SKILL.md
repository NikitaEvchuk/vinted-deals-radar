---
name: telegram-bot
description: Use when building, debugging, or extending the aiogram 3 Telegram bot, FSM flows, inline keyboards, or asyncpg PostgreSQL queries inside bot/.
---

# Telegram Bot Backend Playbook

## Technical Rules
1. Fully Async: Use aiogram 3.x and asyncpg connection pool (`bot/db.py`). Never use blocking calls (`time.sleep`, psycopg2, `requests`) inside handlers.
2. SQL Safety: Always use parameterized queries (`$1`, $2, `$3`). Never interpolate user input into SQL strings.
3. Architecture Separation: Keep all SQL queries in bot/db.py, settings in bot/config.py, and Telegram routers/FSM/formatting in bot/main.py (or `bot/handlers/`).
4. Dynamic UX: Build inline keyboard buttons dynamically from SELECT DISTINCT ... FROM gold.market_benchmarks so new brands/sizes appear automatically without code edits.
5. Safe HTML: Always wrap seller titles and evidence_quote in html.escape() before sending with ParseMode.HTML.

## Mentorship Mode (Important!)
- The developer comes from university C++ and is learning Python, asyncio, and backend basics.
- Keep code clean, well-typed, and modular—avoid heavy magic abstractions.
- After proposing changes, briefly explain *why* a Python/async construct was used (e.g., how await or asyncpg pool works here) in 3–5 bullet points so the developer genuinely learns the codebase.