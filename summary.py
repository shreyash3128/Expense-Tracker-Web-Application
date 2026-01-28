from db import get_connection

conn = get_connection()
cursor = conn.cursor()

month = input("Enter month (MM): ")
year = input("Enter year (YYYY): ")

query = """
SELECT category, SUM(amount)
FROM expenses
WHERE MONTH(expense_date) = %s AND YEAR(expense_date) = %s
GROUP BY category
"""

cursor.execute(query, (month, year))
results = cursor.fetchall()

print("\nCategory-wise Expense Summary")
print("-" * 40)

for category, total in results:
    print(f"{category} : ₹{total}")

cursor.close()
conn.close()
