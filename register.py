# register.py
import tkinter as tk
from tkinter import messagebox
import sqlite3
import re
import random
import threading

BG_DARK = "#0f111a"
FG_LIGHT = "#f5f5f5"
ACCENT_COLOR = "#00ffb3"
ENTRY_BG = "#1e1e2f"
ENTRY_FG = "#ffffff"

FONT_TITLE = ("Segoe UI", 22, "bold")
FONT_LABEL = ("Segoe UI", 12)
FONT_BUTTON = ("Segoe UI", 13, "bold")

def register_screen():
    def send_otp():
        nonlocal generated_otp
        generated_otp = str(random.randint(1000, 9999))
        messagebox.showinfo("OTP Sent", f"Your OTP is: {generated_otp}")

    def verify_and_register():
        entered_otp = otp_var.get()
        if entered_otp != generated_otp:
            messagebox.showerror("Invalid OTP", "The entered OTP is incorrect.")
            return

        name = name_var.get()
        email = email_var.get()
        password = password_var.get()
        confirm = confirm_var.get()

        if not re.match(r"[^@]+@[^@]+\.[^@]+", email):
            messagebox.showerror("Invalid Email", "Please enter a valid email address")
            return
        if password != confirm:
            messagebox.showerror("Password Mismatch", "Passwords do not match")
            return

        try:
            conn = sqlite3.connect("session.db")
            c = conn.cursor()
            c.execute("INSERT INTO users (name, email, password) VALUES (?, ?, ?)", (name, email, password))
            conn.commit()
            conn.close()
            messagebox.showinfo("Success", "🎉 Registered successfully!")
            root.destroy()
            import login
            threading.Thread(target=login.login_screen).start()
        except sqlite3.IntegrityError:
            messagebox.showerror("Error", "Email already exists")

    root = tk.Tk()
    root.title("📝 Register - Virtual Mouse")
    root.geometry("520x640")
    root.configure(bg=BG_DARK)
    root.resizable(False, False)

    tk.Label(root, text="Create Account 🚀", font=FONT_TITLE, bg=BG_DARK, fg=ACCENT_COLOR).pack(pady=20)

    frame = tk.Frame(root, bg=BG_DARK)
    frame.pack(pady=10)

    name_var = tk.StringVar()
    email_var = tk.StringVar()
    password_var = tk.StringVar()
    confirm_var = tk.StringVar()
    otp_var = tk.StringVar()
    generated_otp = ""

    for i, (label_text, var) in enumerate([
        ("👤 Full Name", name_var),
        ("📧 Email", email_var),
        ("🔑 Password", password_var),
        ("🔁 Confirm Password", confirm_var)
    ]):
        tk.Label(frame, text=label_text, font=FONT_LABEL, bg=BG_DARK, fg=FG_LIGHT).grid(row=i*2, column=0, sticky="w", pady=2)
        show = "*" if "Password" in label_text else None
        entry = tk.Entry(frame, textvariable=var, font=FONT_LABEL, bg=ENTRY_BG, fg=ENTRY_FG, insertbackground=ENTRY_FG, show=show, relief="flat", width=35)
        entry.grid(row=i*2+1, column=0, pady=5, ipady=5)

    otp_frame = tk.Frame(root, bg=BG_DARK)
    tk.Label(otp_frame, text="🔒 Enter OTP", font=FONT_LABEL, bg=BG_DARK, fg=FG_LIGHT).pack(anchor="w", padx=50, pady=2)
    tk.Entry(otp_frame, textvariable=otp_var, font=FONT_LABEL, bg=ENTRY_BG, fg=ENTRY_FG, insertbackground=ENTRY_FG, relief="flat", width=20).pack(pady=5, ipady=5)
    otp_frame.pack(pady=10)

    tk.Button(root, text="📨 Send OTP", font=FONT_BUTTON, bg=ACCENT_COLOR, fg=BG_DARK, relief="flat", width=20, command=send_otp).pack(pady=5)
    tk.Button(root, text="✔ Register", font=FONT_BUTTON, bg=ACCENT_COLOR, fg=BG_DARK, relief="flat", width=20, command=verify_and_register).pack(pady=10)
    tk.Button(root, text="← Back to Login", font=FONT_LABEL, bg=BG_DARK, fg=ACCENT_COLOR, bd=0, command=lambda: [root.destroy(), __import__('login').login_screen()]).pack()

    root.mainloop()

if __name__ == "__main__":
    register_screen()
