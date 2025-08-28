import tkinter as tk
from tkinter import messagebox
import sqlite3
import threading
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build
from welcome import launch_welcome
import os
import webbrowser

BG_DARK = "#0f111a"
FG_LIGHT = "#f5f5f5"
ACCENT_COLOR = "#00ffb3"
ENTRY_BG = "#1e1e2f"
ENTRY_FG = "#ffffff"

FONT_TITLE = ("Segoe UI", 22, "bold")
FONT_LABEL = ("Segoe UI", 12)
FONT_BUTTON = ("Segoe UI", 13, "bold")


# ✅ Helper: Save session
def save_session(email):
    conn = sqlite3.connect("session.db")
    c = conn.cursor()
    c.execute("CREATE TABLE IF NOT EXISTS session (email TEXT)")
    c.execute("DELETE FROM session")
    c.execute("INSERT INTO session VALUES (?)", (email,))
    conn.commit()
    conn.close()


def google_sign_in(root):
    """Google login flow"""
    try:
        flow = InstalledAppFlow.from_client_secrets_file(
            'client_secret.json',
            scopes=[
                'https://www.googleapis.com/auth/userinfo.profile',
                'https://www.googleapis.com/auth/userinfo.email',
                'openid'
            ]
        )

        # Run OAuth flow (still shows browser, but we handle redirect properly)
        creds = flow.run_local_server(port=0)





        if creds:
            # Save user session
            conn = sqlite3.connect("session.db")
            c = conn.cursor()
            c.execute("CREATE TABLE IF NOT EXISTS session (email TEXT)")
            c.execute("DELETE FROM session")
            c.execute("INSERT INTO session (email) VALUES (?)", ("google_user@gmail.com",))
            conn.commit()
            conn.close()

            # 🚀 Option 1: Open your welcome.html in same Chrome window
            import os, webbrowser
            path = os.path.abspath("welcome.html")
            webbrowser.open(f"https://prasheeth553.github.io/wel/welcome.html", new=0)

            # 🚀 Option 2: Or directly launch Tkinter welcome screen
            # from welcome import launch_welcome
            # launch_welcome("google_user@gmail.com")

        



        # Get user info
        service = build('oauth2', 'v2', credentials=creds)
        user_info = service.userinfo().get().execute()

        email = user_info['email']
        name = user_info['name']

        # Save user in DB if not exists
        conn = sqlite3.connect("session.db")
        c = conn.cursor()
        c.execute("""CREATE TABLE IF NOT EXISTS users (
                        id INTEGER PRIMARY KEY AUTOINCREMENT,
                        name TEXT, email TEXT, password TEXT)""")
        c.execute("SELECT * FROM users WHERE email=?", (email,))
        user = c.fetchone()
        if not user:
            c.execute("INSERT INTO users (name, email, password) VALUES (?, ?, '')", (name, email))
            conn.commit()

        conn.close()

        # Save session
        save_session(email)

        

        # ✅ Close the Tkinter login window and launch welcome.py
        root.after(200, lambda: [
            root.destroy(),
            launch_welcome_from_google(name)
        ])

    except Exception as e:
        messagebox.showerror("Google Login Failed", str(e))


def launch_welcome_from_google(name):
    import welcome
    welcome.launch_welcome(name)


def login_screen():
    def login():
        email = email_var.get()
        password = password_var.get()

        conn = sqlite3.connect("session.db")
        c = conn.cursor()
        c.execute("SELECT * FROM users WHERE email=? AND password=?", (email, password))
        user = c.fetchone()

        if user:
            save_session(email)
            conn.close()
            messagebox.showinfo("Login Success", "🎉 Logged in successfully!")
            root.destroy()
            import welcome
            welcome.launch_welcome(user[1])
        else:
            conn.close()
            messagebox.showerror("Login Failed", "Invalid email or password")

    def toggle_password():
        if password_entry.cget('show') == '':
            password_entry.config(show='*')
            toggle_btn.config(text='👁️')
        else:
            password_entry.config(show='')
            toggle_btn.config(text='🙈')

    def open_register():
        root.destroy()
        from register import register_screen
        register_screen()

    root = tk.Tk()
    root.title("🔐 Login")
    root.geometry("520x480")
    root.configure(bg=BG_DARK)

    tk.Label(root, text="Welcome Back 👋", font=FONT_TITLE, bg=BG_DARK, fg=ACCENT_COLOR).pack(pady=20)

    frame = tk.Frame(root, bg=BG_DARK)
    frame.pack(pady=10)

    email_var = tk.StringVar()
    password_var = tk.StringVar()

    tk.Label(frame, text="📧 Email", font=FONT_LABEL, bg=BG_DARK, fg=FG_LIGHT).grid(row=0, column=0, sticky="w", pady=2)
    tk.Entry(frame, textvariable=email_var, font=FONT_LABEL, bg=ENTRY_BG, fg=ENTRY_FG,
             insertbackground=ENTRY_FG, relief="flat", width=35).grid(row=1, column=0, pady=5, ipady=5)

    tk.Label(frame, text="🔑 Password", font=FONT_LABEL, bg=BG_DARK, fg=FG_LIGHT).grid(row=2, column=0, sticky="w", pady=2)
    password_entry = tk.Entry(frame, textvariable=password_var, font=FONT_LABEL, bg=ENTRY_BG, fg=ENTRY_FG,
                              insertbackground=ENTRY_FG, relief="flat", width=25, show="*")
    password_entry.grid(row=3, column=0, pady=5, ipady=5, sticky="w")
    toggle_btn = tk.Button(frame, text="👁️", bg=ENTRY_BG, fg=FG_LIGHT, command=toggle_password, bd=0)
    toggle_btn.grid(row=3, column=1, sticky="e")

    tk.Button(root, text="▶ Login", font=FONT_BUTTON, bg=ACCENT_COLOR, fg=BG_DARK,
              relief="flat", width=20, command=login).pack(pady=10)
    tk.Button(root, text="➕ Register", font=FONT_LABEL, bg=BG_DARK, fg=ACCENT_COLOR,
              bd=0, command=open_register).pack()

    tk.Label(root, text="──────────── or ────────────", fg=FG_LIGHT, bg=BG_DARK).pack(pady=8)
    tk.Button(
        root,
        text="🔐 Sign in with Google",
        font=FONT_BUTTON,
        bg="white",
        fg="black",
        width=30,
        command=lambda: threading.Thread(target=google_sign_in, args=(root,)).start()
    ).pack(pady=5)

    root.mainloop()


if __name__ == "__main__":
    login_screen()
