import sqlite3
from pathlib import Path

SCHEMA = Path(__file__).with_name("schema.sql")


def connect(path=":memory:"):
    conn = sqlite3.connect(path)
    conn.executescript(SCHEMA.read_text())
    return conn


def add_part(conn, sku, name, price_cents, reorder_level=5):
    with conn:
        return conn.execute(
            "INSERT INTO parts (sku, name, price_cents, reorder_level) VALUES (?,?,?,?)",
            (sku, name, price_cents, reorder_level)).lastrowid


def add_fitment(conn, part_id, make, model, year_from, year_to):
    with conn:
        conn.execute(
            "INSERT OR IGNORE INTO vehicles (make, model, year_from, year_to) VALUES (?,?,?,?)",
            (make, model, year_from, year_to))
        vehicle_id = conn.execute(
            "SELECT id FROM vehicles WHERE make=? AND model=? AND year_from=?",
            (make, model, year_from)).fetchone()[0]
        conn.execute("INSERT INTO compatibility VALUES (?,?)", (part_id, vehicle_id))


def move_stock(conn, part_id, quantity, reason):
    """Update stock and record the movement in one transaction."""
    with conn:
        cur = conn.execute(
            "UPDATE parts SET stock = stock + ? WHERE id = ? AND stock + ? >= 0",
            (quantity, part_id, quantity))
        if cur.rowcount == 0:
            raise ValueError("unknown part or insufficient stock")
        conn.execute(
            "INSERT INTO stock_movements (part_id, quantity, reason) VALUES (?,?,?)",
            (part_id, quantity, reason))


def parts_for_vehicle(conn, make, model, year):
    return conn.execute(
        """SELECT p.sku, p.name, p.stock FROM parts p
           JOIN compatibility c ON c.part_id = p.id
           JOIN vehicles v ON v.id = c.vehicle_id
           WHERE v.make=? AND v.model=? AND ? BETWEEN v.year_from AND v.year_to
           ORDER BY p.sku""", (make, model, year)).fetchall()


def reorder_report(conn):
    return conn.execute(
        "SELECT sku, name, stock, reorder_level FROM parts "
        "WHERE stock <= reorder_level ORDER BY stock").fetchall()
