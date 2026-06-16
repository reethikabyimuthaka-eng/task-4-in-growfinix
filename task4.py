import tkinter as tk
import time

# -----------------------------
# Functions
# -----------------------------

def update_time():
    """Update clock and date every second."""
    global is_24_hour

    if is_24_hour:
        current_time = time.strftime("%H:%M:%S")
    else:
        current_time = time.strftime("%I:%M:%S %p")

    current_day_date = time.strftime("%A, %d %B %Y")

    time_label.config(text=current_time)
    date_label.config(text=current_day_date)

    root.after(1000, update_time)


def toggle_format():
    """Switch between 12-hour and 24-hour format."""
    global is_24_hour
    is_24_hour = not is_24_hour


def toggle_theme():
    """Switch between light and dark themes."""
    global dark_mode

    dark_mode = not dark_mode

    if dark_mode:
        bg_color = "#1E1E1E"
        fg_color = "white"
    else:
        bg_color = "white"
        fg_color = "black"

    root.config(bg=bg_color)
    time_label.config(bg=bg_color, fg=fg_color)
    date_label.config(bg=bg_color, fg=fg_color)

    format_button.config(bg=bg_color, fg=fg_color)
    theme_button.config(bg=bg_color, fg=fg_color)


def center_window(window, width, height):
    """Center window on screen."""
    screen_width = window.winfo_screenwidth()
    screen_height = window.winfo_screenheight()

    x = int((screen_width / 2) - (width / 2))
    y = int((screen_height / 2) - (height / 2))

    window.geometry(f"{width}x{height}+{x}+{y}")


# -----------------------------
# Main Window
# -----------------------------

root = tk.Tk()
root.title("Digital Clock")

# Window settings
window_width = 600
window_height = 250

center_window(root, window_width, window_height)

root.resizable(False, False)

# Default settings
is_24_hour = False
dark_mode = True

root.configure(bg="#1E1E1E")

# -----------------------------
# Clock Label
# -----------------------------

time_label = tk.Label(
    root,
    font=("Arial", 40, "bold"),
    bg="#1E1E1E",
    fg="white"
)

time_label.pack(pady=20)

# -----------------------------
# Date Label
# -----------------------------

date_label = tk.Label(
    root,
    font=("Arial", 16),
    bg="#1E1E1E",
    fg="white"
)

date_label.pack()

# -----------------------------
# Buttons
# -----------------------------

button_frame = tk.Frame(root, bg="#1E1E1E")
button_frame.pack(pady=20)

format_button = tk.Button(
    button_frame,
    text="Toggle 12/24 Hour",
    command=toggle_format,
    width=15
)

format_button.grid(row=0, column=0, padx=10)

theme_button = tk.Button(
    button_frame,
    text="Light/Dark Mode",
    command=toggle_theme,
    width=15
)

theme_button.grid(row=0, column=1, padx=10)

# Start Clock
update_time()

root.mainloop()
