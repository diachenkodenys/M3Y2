import sqlite3

conn = sqlite3.connect("shop.db")
cursor = conn.cursor()

# Додаємо продукти
cursor.execute(
    "INSERT INTO products (name, price) VALUES (?, ?)",
    ("Ноутбук", 30000)
)

cursor.execute(
    "INSERT INTO products (name, price) VALUES (?, ?)",
    ("Мишка", 500)
)

cursor.execute(
    "INSERT INTO products (name, price) VALUES (?, ?)",
    ("Клавіатура", 1200)
)

# Додаємо замовлення
cursor.execute(
    "INSERT INTO orders (product_id, quantity, customer_id) VALUES (?, ?, ?)",
    (1, 5, 101)
)

cursor.execute(
    "INSERT INTO orders (product_id, quantity, customer_id) VALUES (?, ?, ?)",
    (1, 8, 102)
)

cursor.execute(
    "INSERT INTO orders (product_id, quantity, customer_id) VALUES (?, ?, ?)",
    (2, 12, 103)
)

cursor.execute(
    "INSERT INTO orders (product_id, quantity, customer_id) VALUES (?, ?, ?)",
    (3, 4, 104)
)

conn.commit()

cursor.execute("""
SELECT
    p.name,
    SUM(o.quantity) AS total_quantity,
    SUM(o.quantity * p.price) AS total_profit
FROM products p
JOIN orders o
ON p.product_id = o.product_id
GROUP BY p.product_id
HAVING SUM(o.quantity) > 10
ORDER BY total_quantity DESC
""")

for row in cursor.fetchall():
    print(row)

conn.close()