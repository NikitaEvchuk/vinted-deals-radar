# Project Rules: Vinted Deals Radar

## Overview
End-to-end Data Product: scrapes Vinted listings, enriches them via Gemini Batch API, transforms data through Medallion Architecture (Bronze -> Silver -> Gold) in Supabase PostgreSQL, and serves deals via an `aiogram 3` Telegram bot + BI dashboard.

## Repository Ownership & Strict Boundaries
- **Data Engineer zone:** `data_pipeline/`, `sql/01_*` to `sql/03_*`, `dashboard/`.
- **Backend / Bot zone:** `bot/`, `sql/10_bot_*.sql` (the `bot.*` schema: user subscriptions, sent-deal log, etc.).
- **Shared Contract:** `sql/00_data_contract_gold.sql` and `scripts/seed_mock_gold.py`.

**HARD RULES:**
1. **Never edit files outside the active role's zone** unless the user explicitly asks to cross boundaries.
2. **Data Contract is frozen:** Never rename, drop, or change column types in `gold.market_benchmarks` or `gold.best_deals` without explicitly warning the user that it breaks the bot/pipeline contract.
3. **Read-Only Gold for Bot:** Code in `bot/` MUST ONLY run `SELECT` queries against `gold.*`. Never access `bronze.*`, `silver.*`, Vinted, or Gemini from the bot.
4. **Bot-owned `bot.*` schema:** The bot MAY read and write (`SELECT/INSERT/UPDATE/DELETE`) only in `bot.*`. The bot's DB role gets `SELECT` on `gold.*` plus DML on `bot.*` and nothing else. The data pipeline (`data_pipeline/`, `sql/01_*`-`03_*`) never writes to `bot.*`. Store only the Telegram `user_id`/`chat_id` and user preferences there, no other personal data.
5. **Secrets & Security:** Never hardcode `DATABASE_URL`, `GEMINI_API_KEY`, or `BOT_TOKEN`. Always load via `python-dotenv` from `.env`. Never commit `.env` or `data/raw/*.jsonl`.
6. **Supabase Connection:** Always assume PostgreSQL connection uses Supabase Session Pooler URI (IPv4, port 5432, `sslmode=require`).

## Git Workflow
- Never commit directly to `main`. Work in feature branches (`feat/...`, `fix/...`).
- Keep changes minimal, readable, and easy to explain in a portfolio code review.