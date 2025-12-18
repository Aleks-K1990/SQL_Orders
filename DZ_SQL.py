import sqlite3
conn = sqlite3.connect('Orders.db')
cursor = conn.cursor()

cursor.execute('''
CREATE TABLE IF NOT EXISTS Orders (
id INTEGER PRIMARY KEY,
customer_name TEXT,
order_date DATE,
total_amount INTEGER REAL DEFAULT(0))
''')

cursor.execute(f'''
INSERT INTO Orders (customer_name, order_date, total_amount) VALUES  (?, ?, ?)

''',("Nik", "2025-10-12", 500))

cursor.execute(f'''
INSERT INTO Orders (customer_name, order_date, total_amount) VALUES  (?, ?, ?)

''',("Viktoria", "2025-11-12", 200))

cursor.execute(f'''
INSERT INTO Orders (customer_name, order_date, total_amount) VALUES  (?, ?, ?)

''',("Jhon", "2025-03-15", 450))

cursor.execute('''
SELECT * FROM Orders
''')
orders = cursor.fetchall()
for i in orders:
    print(f"Заказ для {i[1]} от {i[2]}")
    
conn.commit()
conn.close()
