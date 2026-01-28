from flask import Flask, render_template, request, redirect
import sqlite3
import mysql.connector
print("OK")


app = Flask(__name__)

def get_db():
    return sqlite3.connect("expenses.db")

def init_db():
    conn = get_db()
    c = conn.cursor()
    c.execute("""
        CREATE TABLE IF NOT EXISTS expenses (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            amount REAL,
            category TEXT,
            date TEXT,
            note TEXT
        )
    """)
    conn.commit()
    conn.close()

init_db()

@app.route("/", methods=["GET", "POST"])
def home():
    conn = get_db()
    c = conn.cursor()

    if request.method == "POST":
        c.execute(
            "INSERT INTO expenses (amount, category, date, note) VALUES (?, ?, ?, ?)",
            (
                request.form["amount"],
                request.form["category"],
                request.form["date"],
                request.form["note"]
            )
        )
        conn.commit()
        return redirect("/")

    c.execute("SELECT * FROM expenses ORDER BY date DESC")
    expenses = c.fetchall()

    # STEP 3: TOTAL & CATEGORY SUMMARY
    c.execute("SELECT SUM(amount) FROM expenses")
    total = c.fetchone()[0] or 0

    c.execute("SELECT category, SUM(amount) FROM expenses GROUP BY category")
    summary = c.fetchall()

    conn.close()
    return render_template(
        "add_expense.html",
        expenses=expenses,
        total=total,
        summary=summary
    )

@app.route("/edit/<int:id>")
def edit(id):
    conn = get_db()
    c = conn.cursor()
    c.execute("SELECT * FROM expenses WHERE id=?", (id,))
    expense = c.fetchone()
    conn.close()
    return render_template("edit_expense.html", expense=expense)

@app.route("/update/<int:id>", methods=["POST"])
def update(id):
    conn = get_db()
    c = conn.cursor()
    c.execute("""
        UPDATE expenses 
        SET amount=?, category=?, date=?, note=?
        WHERE id=?
    """, (
        request.form["amount"],
        request.form["category"],
        request.form["date"],
        request.form["note"],
        id
    ))
    conn.commit()
    conn.close()
    return redirect("/")

@app.route("/delete/<int:id>", methods=["POST"])
def delete(id):
    conn = get_db()
    c = conn.cursor()
    c.execute("DELETE FROM expenses WHERE id=?", (id,))
    conn.commit()
    conn.close()
    return redirect("/")

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)