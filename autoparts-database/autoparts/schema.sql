PRAGMA foreign_keys = ON;
CREATE TABLE IF NOT EXISTS parts (
  id INTEGER PRIMARY KEY,
  sku TEXT NOT NULL UNIQUE,
  name TEXT NOT NULL,
  price_cents INTEGER NOT NULL CHECK (price_cents >= 0),
  stock INTEGER NOT NULL DEFAULT 0 CHECK (stock >= 0),
  reorder_level INTEGER NOT NULL DEFAULT 5
);
CREATE TABLE IF NOT EXISTS vehicles (
  id INTEGER PRIMARY KEY,
  make TEXT NOT NULL, model TEXT NOT NULL,
  year_from INTEGER NOT NULL, year_to INTEGER NOT NULL CHECK (year_to >= year_from),
  UNIQUE (make, model, year_from)
);
CREATE TABLE IF NOT EXISTS compatibility (
  part_id INTEGER NOT NULL REFERENCES parts(id),
  vehicle_id INTEGER NOT NULL REFERENCES vehicles(id),
  PRIMARY KEY (part_id, vehicle_id)
);
CREATE TABLE IF NOT EXISTS stock_movements (
  id INTEGER PRIMARY KEY,
  part_id INTEGER NOT NULL REFERENCES parts(id),
  quantity INTEGER NOT NULL CHECK (quantity <> 0),
  reason TEXT NOT NULL,
  created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
);
CREATE INDEX IF NOT EXISTS idx_vehicle_lookup ON vehicles(make, model);
