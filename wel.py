# modern_welcome.py
import tkinter as tk
from tkinter import messagebox, Toplevel
from PIL import Image, ImageTk, UnidentifiedImageError
import sqlite3
import os

def launch_welcome(user_name):
    root = tk.Tk()
    root.title("Gesture Virtual Mouse")
    root.geometry("1200x800")
    root.configure(bg="#1e1e1e")

    # --- Top Bar ---
    top_bar = tk.Frame(root, bg="#0d0d0d", height=60)
    top_bar.pack(fill="x")

    welcome_text = f"Welcome, {user_name}"
    tk.Label(top_bar, text=welcome_text, font=("Segoe UI", 16, "bold"), bg="#0d0d0d", fg="#4caf50").pack(side="left", padx=20, pady=10)

    # --- Main Layout Frame (horizontal split) ---
    main_frame = tk.Frame(root, bg="#1e1e1e")
    main_frame.pack(fill="both", expand=True, padx=20, pady=20)

    # --- Button Panel on Left (Centered Vertically & Spaced from Right Panel) ---
    button_panel_outer = tk.Frame(main_frame, bg="#1e1e1e", width=300)
    button_panel_outer.pack(side="left", fill="y", padx=(0, 40))
    button_panel_outer.pack_propagate(False)

    button_panel = tk.Frame(button_panel_outer, bg="#1e1e1e")
    button_panel.place(relx=0.5, rely=0.5, anchor="center")

    style_btn = {
        "font": ("Segoe UI", 12, "bold"),
        "width": 18,
        "padx": 12,
        "pady": 12,
        "bd": 0,
        "relief": "ridge"
    }

    go_btn = tk.Button(button_panel, text="🚀 Let's Go", bg="#4caf50", fg="white", command=lambda: os.system("python main.py"), **style_btn)
    go_btn.pack(pady=10)

    def logout():
        conn = sqlite3.connect("session.db")
        c = conn.cursor()
        c.execute("DELETE FROM session")
        conn.commit()
        conn.close()
        root.destroy()
        import login
        login.login_screen()

    logout_btn = tk.Button(button_panel, text="⛔ Logout", bg="#f44336", fg="white", command=logout, **style_btn)
    logout_btn.pack(pady=10)

    # --- Gesture Grid on Right ---
    gesture_panel = tk.Frame(main_frame, bg="#1e1e1e")
    gesture_panel.pack(side="left", padx=10)

    tk.Label(gesture_panel, text="🖐️ Hand Gesture Guide", font=("Segoe UI", 22, "bold"), fg="#ffffff", bg="#1e1e1e").pack(pady=10)

    grid_frame = tk.Frame(gesture_panel, bg="#1e1e1e")
    grid_frame.pack()

    images = [f"assets/{i}.png" for i in range(1, 10)]
    texts = [
        "Move Cursor", "Left Click", "Right Click",
        "Drag & Drop", "Scroll", "Exit",
        "Open Tab", "Open Link", "Custom Action"
    ]

    descriptions = [
        "Raise your index finger to control the cursor.",
        "Touch thumb and index finger to perform a left click.",
        "Touch thumb and middle finger to perform a right click.",
        "Hold thumb and index finger for drag and drop.",
        "Use all fingers up or special position to scroll.",
        "Spider-Man sign (thumb + index + pinky) to exit.",
        "Thumb + pinky up (others down) to open new tab.",
        "Victory sign to open link.",
        "Custom gesture to launch BMW page or YouTube."
    ]

    loaded_images = []

    def show_details(index):
        detail = Toplevel(root)
        detail.title(texts[index])
        detail.geometry("400x400")
        detail.configure(bg="#2e2e2e")

        try:
            img = Image.open(images[index]).convert("RGB").resize((180, 100))
            tk_img = ImageTk.PhotoImage(img)
            loaded_images.append(tk_img)
            tk.Label(detail, image=tk_img, bg="#2e2e2e").pack(pady=10)
        except (FileNotFoundError, UnidentifiedImageError) as e:
            tk.Label(detail, text=f"[Image Error: {e}]", bg="#2e2e2e", fg="white").pack(pady=10)

        tk.Label(detail, text=texts[index], font=("Segoe UI", 16, "bold"), fg="#4caf50", bg="#2e2e2e").pack(pady=5)
        tk.Label(detail, text=descriptions[index], font=("Segoe UI", 12), wraplength=300, fg="#f5f5f5", bg="#2e2e2e").pack(pady=10)
        tk.Button(detail, text="Close", command=detail.destroy, bg="#f44336", fg="white", font=("Segoe UI", 10, "bold")).pack(pady=20)

    for i in range(3):
        for j in range(3):
            idx = i * 3 + j

            card = tk.Frame(grid_frame, bg="#2e2e2e", width=240, height=160, highlightthickness=0, bd=0)
            card.grid(row=i, column=j, padx=25, pady=25)
            card.grid_propagate(False)

            try:
                pil_img = Image.open(images[idx]).convert("RGB").resize((180, 100))
                img = ImageTk.PhotoImage(pil_img)
                loaded_images.append(img)
                img_label = tk.Label(card, image=img, bg="#2e2e2e", cursor="hand2")
                img_label.pack(pady=(10, 5))
                img_label.bind("<Button-1>", lambda e, i=idx: show_details(i))
            except (FileNotFoundError, UnidentifiedImageError) as e:
                img_label = tk.Label(card, text=f"[Image Error: {e}]", bg="#2e2e2e", fg="white")
                img_label.pack(pady=(10, 5))

            tk.Label(card, text=texts[idx], font=("Segoe UI", 11), fg="#f5f5f5", bg="#2e2e2e").pack()

    root.mainloop()













    # modern_welcome.py
import tkinter as tk
from tkinter import messagebox, Toplevel
from PIL import Image, ImageTk, UnidentifiedImageError
import sqlite3
import os
import threading
import time

def launch_welcome(user_name):
    root = tk.Tk()
    root.title("Gesture Virtual Mouse")
    root.geometry("1200x800")
    root.configure(bg="#1e1e1e")

    is_dark_mode = True

    def toggle_theme():
        nonlocal is_dark_mode
        is_dark_mode = not is_dark_mode
        bg_color = "#1e1e1e" if is_dark_mode else "#ffffff"
        fg_color = "#f5f5f5" if is_dark_mode else "#000000"
        btn_color = "#4caf50" if is_dark_mode else "#2e7d32"
        logout_color = "#f44336" if is_dark_mode else "#c62828"

        root.configure(bg=bg_color)
        top_bar.configure(bg=bg_color)
        for widget in top_bar.winfo_children():
            widget.configure(bg=bg_color, fg=fg_color)
        button_panel_outer.configure(bg=bg_color)
        button_panel.configure(bg=bg_color)
        for widget in button_panel.winfo_children():
            if "Logout" in widget.cget("text"):
                widget.configure(bg=logout_color, fg="white")
            else:
                widget.configure(bg=btn_color, fg="white")
        gesture_panel.configure(bg=bg_color)
        for widget in gesture_panel.winfo_children():
            widget.configure(bg=bg_color, fg=fg_color)

    # --- Top Bar ---
    top_bar = tk.Frame(root, bg="#0d0d0d", height=60)
    top_bar.pack(fill="x")

    welcome_text = f"Welcome, {user_name}"
    tk.Label(top_bar, text=welcome_text, font=("Segoe UI", 16, "bold"), bg="#0d0d0d", fg="#4caf50").pack(side="left", padx=20, pady=10)
    tk.Button(top_bar, text="🌗 Toggle Theme", font=("Segoe UI", 10), command=toggle_theme, bg="#444", fg="white").pack(side="right", padx=20)

    # --- Main Layout Frame ---
    main_frame = tk.Frame(root, bg="#1e1e1e")
    main_frame.pack(fill="both", expand=True, padx=20, pady=20)

    button_panel_outer = tk.Frame(main_frame, bg="#1e1e1e", width=300)
    button_panel_outer.pack(side="left", fill="y", padx=(0, 40))
    button_panel_outer.pack_propagate(False)

    button_panel = tk.Frame(button_panel_outer, bg="#1e1e1e")
    button_panel.place(relx=0.5, rely=0.5, anchor="center")

    style_btn = {
        "font": ("Segoe UI", 12, "bold"),
        "width": 18,
        "padx": 12,
        "pady": 12,
        "bd": 0,
        "relief": "ridge"
    }

    progress = tk.DoubleVar()
    def run_main_with_progress():
        progress_bar = tk.Toplevel(root)
        progress_bar.title("Launching")
        progress_bar.geometry("300x100")
        tk.Label(progress_bar, text="Starting virtual mouse system...").pack(pady=10)
        bar = tk.ttk.Progressbar(progress_bar, length=250, mode='determinate', variable=progress)
        bar.pack(pady=10)

        def load():
            for i in range(101):
                progress.set(i)
                time.sleep(0.01)
            progress_bar.destroy()
            os.system("python main.py")

        threading.Thread(target=load).start()

    tk.Button(button_panel, text="🚀 Let's Go", bg="#4caf50", fg="white", command=run_main_with_progress, **style_btn).pack(pady=10)

    def logout():
        conn = sqlite3.connect("session.db")
        c = conn.cursor()
        c.execute("DELETE FROM session")
        conn.commit()
        conn.close()
        root.destroy()
        import login
        login.login_screen()

    tk.Button(button_panel, text="⛔ Logout", bg="#f44336", fg="white", command=logout, **style_btn).pack(pady=10)

    gesture_panel = tk.Frame(main_frame, bg="#1e1e1e")
    gesture_panel.pack(side="left", padx=10)

    tk.Label(gesture_panel, text="🖐️ Hand Gesture Guide", font=("Segoe UI", 22, "bold"), fg="#ffffff", bg="#1e1e1e").pack(pady=10)

    grid_frame = tk.Frame(gesture_panel, bg="#1e1e1e")
    grid_frame.pack()

    images = [f"assets/{i}.png" for i in range(1, 10)]
    texts = [
        "Move Cursor", "Left Click", "Right Click",
        "Drag & Drop", "Scroll", "Exit",
        "Open Tab", "Open Link", "Custom Action"
    ]
    descriptions = [
        "Raise your index finger to control the cursor.",
        "Touch thumb and index finger to perform a left click.",
        "Touch thumb and middle finger to perform a right click.",
        "Hold thumb and index finger for drag and drop.",
        "Use all fingers up or special position to scroll.",
        "Spider-Man sign (thumb + index + pinky) to exit.",
        "Thumb + pinky up (others down) to open new tab.",
        "Victory sign to open link.",
        "Custom gesture to launch BMW page or YouTube."
    ]
    loaded_images = []

    def show_details(index):
        detail = Toplevel(root)
        detail.title(texts[index])
        detail.geometry("400x400")
        detail.configure(bg="#2e2e2e")

        try:
            img = Image.open(images[index]).convert("RGB").resize((180, 100))
            tk_img = ImageTk.PhotoImage(img)
            loaded_images.append(tk_img)
            tk.Label(detail, image=tk_img, bg="#2e2e2e").pack(pady=10)
        except Exception as e:
            tk.Label(detail, text=f"[Image Error: {e}]", bg="#2e2e2e", fg="white").pack(pady=10)

        tk.Label(detail, text=texts[index], font=("Segoe UI", 16, "bold"), fg="#4caf50", bg="#2e2e2e").pack(pady=5)
        tk.Label(detail, text=descriptions[index], font=("Segoe UI", 12), wraplength=300, fg="#f5f5f5", bg="#2e2e2e").pack(pady=10)
        tk.Button(detail, text="Close", command=detail.destroy, bg="#f44336", fg="white", font=("Segoe UI", 10, "bold")).pack(pady=20)

    for i in range(3):
        for j in range(3):
            idx = i * 3 + j
            card = tk.Frame(grid_frame, bg="#2e2e2e", width=240, height=160, highlightthickness=0, bd=0)
            card.grid(row=i, column=j, padx=25, pady=25)
            card.grid_propagate(False)

            try:
                pil_img = Image.open(images[idx]).convert("RGB").resize((180, 100))
                img = ImageTk.PhotoImage(pil_img)
                loaded_images.append(img)
                img_label = tk.Label(card, image=img, bg="#2e2e2e", cursor="hand2")
                img_label.pack(pady=(10, 5))
                img_label.bind("<Button-1>", lambda e, i=idx: show_details(i))
            except Exception as e:
                img_label = tk.Label(card, text=f"[Image Error: {e}]", bg="#2e2e2e", fg="white")
                img_label.pack(pady=(10, 5))

            tk.Label(card, text=texts[idx], font=("Segoe UI", 11), fg="#f5f5f5", bg="#2e2e2e").pack()

    root.mainloop()
