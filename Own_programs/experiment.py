import tkinter as tk
import ctypes

root = tk.Tk()

# Make window transparent
root.overrideredirect(True)
root.attributes("-topmost", True)
root.attributes("-transparentcolor", "black")

# Cover the screen
width = root.winfo_screenwidth()
height = root.winfo_screenheight()

root.geometry(f"{width}x{height}+0+0")

# Create transparent canvas
canvas = tk.Canvas(
    root,
    bg="black",
    highlightthickness=0
)
canvas.pack(fill="both", expand=True)

# Draw red dot in screen center
x = width // 2
y = height // 2

canvas.create_oval(
    x-15, y-15,
    x+15, y+15,
    fill="red",
    outline="red"
)

# Make overlay click-through
hwnd = root.winfo_id()

GWL_EXSTYLE = -20
WS_EX_LAYERED = 0x80000
WS_EX_TRANSPARENT = 0x20
WS_EX_TOOLWINDOW = 0x80

user32 = ctypes.windll.user32

style = user32.GetWindowLongW(hwnd, GWL_EXSTYLE)

user32.SetWindowLongW(
    hwnd,
    GWL_EXSTYLE,
    style | WS_EX_LAYERED | WS_EX_TRANSPARENT | WS_EX_TOOLWINDOW
)

root.mainloop()