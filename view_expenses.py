from db import get_connection

# connect to database
conn = get_connection()
cursor = conn.cursor()

# fetch all expenses
cursor.execute("SELECT * FROM expenses")
rows = cursor.fetchall()

print("\nID | Amount | Category | Date | Note")
print("-" * 50)

# display each expense
for row in rows:
    print(row)

# close connection
cursor.close()
conn.close()
