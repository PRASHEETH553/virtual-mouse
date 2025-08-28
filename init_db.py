import sqlite3

# Connect to the session.db (will create if it doesn't exist)
conn = sqlite3.connect("session.db")
c = conn.cursor()

# Create users table
c.execute('''
    CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        email TEXT UNIQUE NOT NULL,
        password TEXT NOT NULL
    )
''')

# Save and close
conn.commit()
conn.close()

print("✅ Database initialized and users table created.")
