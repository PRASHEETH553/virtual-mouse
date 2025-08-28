import sqlite3
from login import login_screen
from welcome import launch_welcome

def check_session():
    conn = sqlite3.connect("session.db")
    c = conn.cursor()
    c.execute("CREATE TABLE IF NOT EXISTS session (email TEXT)")
    c.execute("SELECT email FROM session")
    row = c.fetchone()
    conn.close()
    return row[0] if row else None

def main():
    user = check_session()
    if user:
        launch_welcome(user)
    else:
        login_screen()

if __name__ == "__main__":
    main()
