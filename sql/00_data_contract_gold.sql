-- =============================================================================
-- SHARED DATA CONTRACT: Gold Layer (vinted-deals-radar)
-- =============================================================================
-- Ownership: Shared between data engineer and backend (read-only).
-- Rule: Never rename, drop, or change column types here without
--                   explicitly agreeing with the bot side first.
-- =============================================================================

CREATE SCHEMA IF NOT EXISTS gold;


CREATE TABLE IF NOT EXISTS gold.market_benchmarks (
    category          TEXT          NOT NULL,
    brand             TEXT          NOT NULL,	
    size_norm         TEXT          NOT NULL,
    condition         TEXT          NOT NULL,
    sample_size       INTEGER       NOT NULL CHECK (sample_size > 0),
    median_price_pln  NUMERIC(10,2) NOT NULL,
    p25_price_pln     NUMERIC(10,2) NOT NULL,
    p75_price_pln     NUMERIC(10,2) NOT NULL,
    refreshed_at      TIMESTAMPTZ   NOT NULL,
    PRIMARY KEY (category, brand, size_norm, condition)
);


CREATE TABLE IF NOT EXISTS gold.best_deals (
    item_id               BIGINT        PRIMARY KEY,
    title                 TEXT          NOT NULL,
    category              TEXT          NOT NULL,
    brand                 TEXT          NOT NULL,
    size_norm             TEXT,
    condition             TEXT,
    price_pln             NUMERIC(10,2) NOT NULL, 
    total_item_price_pln  NUMERIC(10,2) NOT NULL, 
    median_price_pln      NUMERIC(10,2) NOT NULL,
    discount_pct          NUMERIC(5,2)  NOT NULL, 
    deal_score            NUMERIC(5,2)  NOT NULL, 
    favourite_count       INTEGER       NOT NULL DEFAULT 0,
    defect_level          TEXT          CHECK (defect_level IN ('none', 'minor', 'major')),
    real_fit              TEXT,
    style_tag             TEXT,
    item_url              TEXT          NOT NULL,  
    photo_url             TEXT,
    listed_at             TIMESTAMPTZ,            
    refreshed_at          TIMESTAMPTZ   NOT NULL
);

CREATE INDEX IF NOT EXISTS idx_best_deals_score
    ON gold.best_deals (deal_score DESC);

CREATE INDEX IF NOT EXISTS idx_best_deals_filters
    ON gold.best_deals (category, brand, size_norm, price_pln);
