import pytest
from autoparts import db


@pytest.fixture
def shop():
    conn = db.connect()
    part = db.add_part(conn, "A-1", "Pads", 100)
    db.add_fitment(conn, part, "Ford", "Focus", 2010, 2015)
    return conn, part


def test_cannot_oversell_and_nothing_is_logged(shop):
    conn, part = shop
    with pytest.raises(ValueError):
        db.move_stock(conn, part, -1, "sale")
    assert conn.execute("SELECT COUNT(*) FROM stock_movements").fetchone()[0] == 0


def test_year_range(shop):
    conn, _ = shop
    assert db.parts_for_vehicle(conn, "Ford", "Focus", 2015)
    assert not db.parts_for_vehicle(conn, "Ford", "Focus", 2016)
