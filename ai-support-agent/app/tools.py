import sqlite3


def create_support_ticket(customer_name: str, issue: str) -> str:

    conn = sqlite3.connect("support.db")
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS tickets (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            customer_name TEXT,
            issue TEXT
        )
    """)

    cursor.execute(
        "INSERT INTO tickets (customer_name, issue) VALUES (?, ?)",
        (customer_name, issue)
    )

    ticket_id = cursor.lastrowid

    conn.commit()
    conn.close()

    return f"Ticket #{ticket_id} created successfully"
