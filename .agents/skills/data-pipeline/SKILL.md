---
name: data-pipeline
description: Use when working on Vinted scraping, Gemini Batch API enrichment, PostgreSQL Bronze/Silver/Gold SQL transformations, data quality checks, or BI analytics in data_pipeline/ and sql/.
---

# Data Engineering & Analytics Playbook

## 1. Scraping (`data_pipeline/scraper/`)
- Prefer intercepting Vinted's internal JSON API (`https://api.vinted.pl/svc-catalogue/items`, formerly `/api/v2/catalog/items`) via Playwright network listeners over brittle CSS/HTML scraping.
- Always implement checkpointing: read existing `item_id`s from `data/raw/*.jsonl` before scraping, and append each new item immediately with `flush()`.
- Enforce human-like randomized delays (`2.5–5.5s`) and exponential backoff on HTTP `403`/`429`.

## 2. LLM Enrichment (`data_pipeline/enrichment/`)
- Use the official `google-genai` Python SDK with Gemini Batch API (JSONL input/output).
- Zero-hallucination settings are mandatory: `temperature=0.0`, strict Pydantic schema (`ListingEnrichment`) with `Enum` fields (`defect_level`, `real_fit`, `style_tag`), `Optional[bool]` for `has_tags` (never guess `False` if omitted), and verbatim `evidence_quote` extracted directly from seller text.
- Validate every returned batch row through `ListingEnrichment.model_validate_json()` before loading to Bronze.

## 3. PostgreSQL Medallion Layers (`sql/`)
- **Bronze:** Append-only raw JSONB + raw validated LLM outputs. Never mutate raw payloads.
- **Silver:** Deduplicate by `item_id` (`ROW_NUMBER() OVER (PARTITION BY item_id ORDER BY scraped_at DESC)`), normalize currency to PLN, clean `size_norm`, filter out `is_kids_or_fake_flag = TRUE` and price outliers (`< 20` or `> 5000` PLN).
- **Gold:** Wrap `TRUNCATE` + `INSERT` inside a single transaction (`BEGIN; ... COMMIT;`) so the Telegram bot never reads empty tables. Calculate `median_price_pln`, `p25_price_pln`, `p75_price_pln` using `PERCENTILE_CONT` excluding `defect_level = 'major'`.

## Collaboration Style
- Act as a pragmatic Senior Data Engineer. Before writing multi-file code, briefly explain the plan and edge cases. Do not over-engineer with Airflow/Kafka unless requested.