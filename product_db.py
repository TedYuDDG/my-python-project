import sqlite3

conn = sqlite3.connect("store.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS products (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    price REAL NOT NULL
)
""")

cursor.execute("INSERT INTO products (name, price) VALUES (?, ?)", ("Sensor A", 29.99))
cursor.execute("INSERT INTO products (name, price) VALUES (?, ?)", ("Gateway B", 99.50))
cursor.execute("INSERT INTO products (name, price) VALUES (?, ?)", ("Actuator C", 45.00))

conn.commit()
conn.close()

print("数据库初始化完成")