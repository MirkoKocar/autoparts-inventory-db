from autoparts import db

conn = db.connect()
pad = db.add_part(conn, "BRK-001", "Front brake pads", 4500)
oil = db.add_part(conn, "FLT-002", "Oil filter", 900)
db.add_fitment(conn, pad, "Toyota", "Corolla", 2014, 2019)
db.add_fitment(conn, oil, "Toyota", "Corolla", 2014, 2019)
db.move_stock(conn, pad, 20, "purchase")
db.move_stock(conn, oil, 3, "purchase")
print("Fits Corolla 2017:", db.parts_for_vehicle(conn, "Toyota", "Corolla", 2017))
print("Reorder:", db.reorder_report(conn))
