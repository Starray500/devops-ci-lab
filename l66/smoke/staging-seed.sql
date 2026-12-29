CREATE TABLE IF NOT EXISTS items (
    sku   text PRIMARY KEY,
    name  text NOT NULL,
    stock integer NOT NULL CHECK (stock >= 0)
);
INSERT INTO items VALUES ('SMOKE-1', 'Smoke test item', 1000000)
ON CONFLICT DO NOTHING;
