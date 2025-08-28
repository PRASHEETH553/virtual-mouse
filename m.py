import tkinter as tk
from tkinter import messagebox
import threading
import virtual_mouse
import time
import subprocess
import datetime

# ---- STARTUP ANIMATION FUNCTION ----
def show_startup_animation(canvas, logo):
    for i in range(0, 255, 5):
        color = f"#{i:02x}{255 - i:02x}{255:02x}"  # Gradually changes color
        canvas.itemconfig(logo, fill=color)
        canvas.update()
        time.sleep(0.01)  # Controls speed of animation

# ---- LAUNCH VIRTUAL MOUSE ----
import sys  # Add this at the top if not already
# ...

def launch_virtual_mouse():
    try:
    #    messagebox.showinfo(
    #        "AI Mouse Activated",
    #        "🖐️ Virtual Mouse is starting...\n✋ Use Spider-Man gesture or press ESC to stop."
    #    )
        # Use sys.executable to guarantee same interpreter (with mediapipe)
        threading.Thread(target=virtual_mouse.start_virtual_mouse, daemon=True).start()

    except Exception as e:
        messagebox.showerror("Error", f"Failed to launch virtual mouse: {e}")

# ---- MAIN WINDOW SETUP ----
root = tk.Tk()
root.title("✨ AI Virtual Mouse Controller")
root.geometry("1000x650")
root.configure(bg="#0f111a")  # Dark background
root.minsize(800, 500)
root.resizable(True, True)

# ---- STARTUP CANVAS & LOGO ----
startup_canvas = tk.Canvas(root, width=1000, height=650, bg="#0f111a", highlightthickness=0)
startup_canvas.pack(fill="both", expand=True)

logo_text = startup_canvas.create_text(
    500, 250,
    text="🖱️ AI Virtual Mouse",
    font=("Segoe UI", 38, "bold"),
    fill="#00ffd5"
)
# Start animation in a separate thread
threading.Thread(target=show_startup_animation, args=(startup_canvas, logo_text), daemon=True).start()

# ---- GUI THAT SHOWS AFTER STARTUP ----
def show_main_gui():
    startup_canvas.pack_forget()  # Remove startup animation

    # Top bar like a title bar
    top_frame = tk.Frame(root, bg="#1e1e1e", height=40)
    top_frame.pack(fill="x", side="top")

    app_title = tk.Label(
        top_frame,
        text="AI Virtual Mouse",
        fg="white",
        bg="#1e1e1e",
        font=("Segoe UI", 14, "bold")
    )
    app_title.pack(side="left", padx=20, pady=5)

    # Main content area
    main_frame = tk.Frame(root, bg="#0f111a")
    main_frame.pack(fill="both", expand=True)

    # Instruction label
    info_label = tk.Label(
        main_frame,
        text="Welcome to Gesture Controlled OS\nUse hand gestures to control your system",
        fg="white",
        bg="#0f111a",
        font=("Segoe UI", 16)
    )
    info_label.pack(pady=60)

    # --- BUTTON STYLE SETTINGS ---
    button_width = 25
    button_height = 2
    button_font = ("Segoe UI", 14, "bold")

    # Start Button
    start_btn = tk.Button(
        main_frame,
        text="▶ Start Virtual Mouse",
        font=button_font,
        bg="#00ffb3",
        fg="#0f111a",
        relief="flat",
        width=button_width,
        height=button_height,
        command=lambda: threading.Thread(target=launch_virtual_mouse, daemon=True).start()
    )
    start_btn.pack(pady=10)

    # Exit Button - SAME SIZE as Start Button
    exit_btn = tk.Button(
        main_frame,
        text="✖ Exit App",
        font=button_font,
        bg="#ff5c5c",
        fg="white",
        relief="flat",
        width=button_width,
        height=button_height,
        command=root.destroy
    )
    exit_btn.pack(pady=10)

    # Developer credit footer
    footer = tk.Label(
        main_frame,
        text="Developed by Prasheeth ✨",
        font=("Segoe UI", 10),
        bg="#0f111a",
        fg="#555"
    )
    footer.pack(side="bottom", pady=10)

    # Simulated taskbar
    taskbar = tk.Frame(root, bg="#1c1f2e", height=40)
    taskbar.pack(fill="x", side="bottom")

    # Clock
    clock_label = tk.Label(taskbar, font=("Segoe UI", 10), fg="#aaa", bg="#1c1f2e")
    clock_label.pack(side="right", padx=10)

    # Pinned icons
    pinned = tk.Label(taskbar, text="📁  🌐  🎵", font=("Segoe UI", 12), fg="#888", bg="#1c1f2e")
    pinned.pack(side="left", padx=15)

    # Clock updater function
    def update_clock():
        now = datetime.datetime.now().strftime("%H:%M:%S")
        clock_label.config(text=now)
        root.after(1000, update_clock)  # Update every second

    update_clock()

# ---- DELAY TO SHOW MAIN GUI AFTER ANIMATION ----
root.after(2200, show_main_gui)

# ---- START THE APPLICATION ----
root.mainloop()

