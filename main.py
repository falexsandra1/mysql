import mysql.connector

# Подключаемся к базе данных shop_db
conn = mysql.connector.connect(
    host="127.0.0.1",
    user="root",
    password="1234",
    database="shop_db"
)

cursor = conn.cursor()

# Выводим список всех таблиц в базе
cursor.execute("SHOW TABLES;")
print("Подключение успешно! Таблицы в shop_db:")
for table in cursor.fetchall():
    print("-", table[0])

# Проверяем записи из таблицы products
cursor.execute("SELECT * FROM products;")
rows = cursor.fetchall()
print(f"\nЗаписей в таблице products: {len(rows)}")
for row in rows:
    print(row)

cursor.close()
conn.close()