from db import get_connection

conn = get_connection()
cursor = conn.cursor()

expense_id = input("Enter Expense ID to delete: ")

query = "DELETE FROM expenses WHERE id = %s"
cursor.execute(query, (expense_id,))
conn.commit()

if cursor.rowcount > 0:
    print("🗑️ Expense Deleted Successfully")
else:
    print("❌ Expense ID not found")

cursor.close()
conn.close()
