-- The table the imported Boomi process writes to (episode 4). Runs once, on the first start.
CREATE TABLE IF NOT EXISTS boomi_orders (id text, total numeric);
