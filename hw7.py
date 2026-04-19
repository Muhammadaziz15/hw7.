import sqlite3

conn = sqlite3.connect('products.db')
cursor = conn.cursor()

cursor.execute('''
CREATE TABLE IF NOT EXISTS products (
    id INTEGER PRIMARY KEY,
    name TEXT NOT NULL,
    price REAL NOT NULL
)
''')

products = [
    ('Laptop', 1200.00),
    ('Mouse', 25.50),
    ('Keyboard', 75.00),
    ('Monitor', 300.00),
    ('Headphones', 150.00)
]

cursor.executemany('INSERT INTO products (name, price) VALUES (?, ?)', products)
conn.commit()

print("Все товары:")
cursor.execute('SELECT * FROM products')
rows = cursor.fetchall()
for row in rows:
    print(row)

print("\nТовары с ценой больше 500:")
cursor.execute('SELECT * FROM products WHERE price > 500')
rows = cursor.fetchall()
for row in rows:
    print(row)

print("\nНазвание и цена товаров:")
cursor.execute('SELECT name, price FROM products')
rows = cursor.fetchall()
for row in rows:
    print(row)

print("\nУдаление товара с id=1")
cursor.execute('DELETE FROM products WHERE id = 1')
conn.commit()

print("\nВсе товары после удаления:")
cursor.execute('SELECT * FROM products')
rows = cursor.fetchall()
for row in rows:
    print(row)

conn.close()

conn.close()
