
import sqlite3

connection = sqlite3.connect("database/weather_data.db")
cursor = connection.cursor()

tables = cursor.execute(
    "SELECT name FROM sqlite_master WHERE type='table'"
).fetchall()

for table in tables:
    table_name = table[0]

    if table_name == "sqlite_sequence":
        continue

    print("\nTABLE:", table_name)

    columns = cursor.execute(
        f"PRAGMA table_info({table_name})"
    ).fetchall()

    for column in columns:
        print("Column:", column[1], "| Type:", column[2])

    foreign_keys = cursor.execute(
        f"PRAGMA foreign_key_list({table_name})"
    ).fetchall()

    for key in foreign_keys:
        print("Foreign Key:", key[3], "->", key[2] + "." + key[4])

connection.close()
