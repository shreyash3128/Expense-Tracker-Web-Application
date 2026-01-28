from db import get_connection

amount = float(input("Enter amount: "))
category = input("Enter category: ")
date = input("Enter date (YYYY-MM-DD): ")
note = input("Enter note: ")

conn = get_connection()
cursor = conn.cursor()

query = """
INSERT INTO expenses (amount, category, expense_date, note)
VALUES (%s, %s, %s, %s)
"""


cursor.execute(query, (amount, category, date, note))
conn.commit()

print("✅ Expense Added Successfully")

cursor.close()
conn.close()
