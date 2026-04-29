import tkinter as tk
import time
import math

def update_clock():
    canvas.delete("hands")

    # Get current time
    t = time.localtime()
    sec = t.tm_sec
    minute = t.tm_min
    hour = t.tm_hour % 12

    # Center of clock
    cx, cy = 150, 150
    radius = 100

    # Angles
    sec_angle = math.radians(sec * 6 - 90)
    min_angle = math.radians(minute * 6 - 90)
    hour_angle = math.radians((hour * 30) + (minute * 0.5) - 90)

    # Second hand
    sx = cx + radius * math.cos(sec_angle)
    sy = cy + radius * math.sin(sec_angle)
    canvas.create_line(cx, cy, sx, sy, fill="red", tags="hands")

    # Minute hand
    mx = cx + (radius - 20) * math.cos(min_angle)
    my = cy + (radius - 20) * math.sin(min_angle)
    canvas.create_line(cx, cy, mx, my, width=3, fill="blue", tags="hands")

    # Hour hand
    hx = cx + (radius - 40) * math.cos(hour_angle)
    hy = cy + (radius - 40) * math.sin(hour_angle)
    canvas.create_line(cx, cy, hx, hy, width=5, fill="black", tags="hands")

    # Repeat every second
    root.after(1000, update_clock)

# GUI setup
root = tk.Tk()
root.title("Round Watch")

canvas = tk.Canvas(root, width=300, height=300, bg="white")
canvas.pack()

# Clock circle
canvas.create_oval(50, 50, 250, 250)

# Start clock
update_clock()

root.mainloop()