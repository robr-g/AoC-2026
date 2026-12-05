import sqlite3

#input = "C:/Users/rpgat/Desktop/AoC 2026/Day1/input/test.txt"
input = "C:/Users/rpgat/Desktop/AoC 2026/Day1/input/puzzle.txt"

with open(input,"r") as data:
    lines = data.read().splitlines()
    values = []
    for line in lines:
        values.append(line)
    create_table = f"CREATE TABLE containers (ID INT);"
    insert_values = f"INSERT INTO containers (ID) VALUES ({"),(".join(lines)});"

select_answer = "SELECT ID FROM containers GROUP BY ID ORDER BY COUNT(*) DESC LIMIT 3;"

temp_db = sqlite3.connect(":memory:")
cursor = temp_db.cursor()
temp_db.commit()

cursor.execute(create_table)
cursor.execute(insert_values)
cursor.execute(select_answer)

answer = 1
for result in cursor.fetchall():
    answer *= result[0]

print(answer)