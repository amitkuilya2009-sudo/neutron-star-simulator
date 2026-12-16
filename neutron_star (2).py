import tkinter as tk
import math
import random

# Animated Neutron Star — uses only Python's built-in tkinter.
W, H = 1000, 700
CX, CY = W // 2, H // 2
ROOT_BG = "#050816"

root = tk.Tk()
root.title("Neutron Star — Pulsar Simulation")
root.geometry(f"{W}x{H}")
root.configure(bg=ROOT_BG)
root.resizable(False, False)

canvas = tk.Canvas(root, width=W, height=H, bg=ROOT_BG, highlightthickness=0)
canvas.pack()

# Background stars
random.seed(12)
for _ in range(180):
    x, y = random.randrange(W), random.randrange(H)
    r = random.choice((1, 1, 1, 2))
    color = random.choice(("#26375f", "#536b9b", "#8299c7", "#ffffff"))
    canvas.create_oval(x-r, y-r, x+r, y+r, fill=color, outline="")

canvas.create_text(CX, 42, text="NEUTRON STAR  /  PULSAR", fill="#dceaff",
                   font=("Segoe UI", 22, "bold"))
canvas.create_text(CX, 72, text="A tiny stellar remnant with extreme density and a powerful magnetic field",
                   fill="#8297bd", font=("Segoe UI", 10))

# Magnetic field curves, redrawn each frame
def field_points(angle, scale=1.0):
    pts = []
    # Dipole-like curves around the star
    for i in range(121):
        t = -1.35 + 2.7 * i / 120
        radius = 190 * scale * (0.35 + 0.65 * math.cos(t) ** 2)
        a = t + angle
        pts.extend((CX + radius * math.cos(a), CY + radius * math.sin(a) * 0.62))
    return pts

# Accretion / particle specks
particles = []
for _ in range(90):
    a = random.random() * math.tau
    rr = random.uniform(115, 225)
    particles.append([a, rr, random.uniform(0.5, 1.5)])

phase = 0.0

def draw():
    global phase
    canvas.delete("dynamic")

    # Magnetic field loops
    for offset in (0, math.pi):
        pts = field_points(phase * 0.35 + offset, 1.0)
        canvas.create_line(*pts, fill="#244b9a", width=2, smooth=True, tags="dynamic")
        pts2 = field_points(phase * 0.35 + offset, 1.13)
        canvas.create_line(*pts2, fill="#142c60", width=1, smooth=True, tags="dynamic")

    # Rotating pulsar beams
    beam_angle = phase * 1.8
    for sign in (-1, 1):
        a = beam_angle + (0 if sign == 1 else math.pi)
        x1, y1 = CX + math.cos(a) * 65, CY + math.sin(a) * 65
        x2, y2 = CX + math.cos(a) * 310, CY + math.sin(a) * 190
        canvas.create_line(x1, y1, x2, y2, fill="#65dfff", width=13,
                           capstyle=tk.ROUND, tags="dynamic")
        canvas.create_line(x1, y1, x2, y2, fill="#d9faff", width=3,
                           capstyle=tk.ROUND, tags="dynamic")

    # Soft outer glow
    for r, color in ((105, "#102d62"), (92, "#174b8b"), (80, "#236eb0")):
        canvas.create_oval(CX-r, CY-r, CX+r, CY+r, fill=color, outline="", tags="dynamic")

    # Star surface with a subtle rotating highlight
    canvas.create_oval(CX-68, CY-68, CX+68, CY+68, fill="#b9eaff",
                       outline="#e7fbff", width=3, tags="dynamic")
    hx = CX + math.cos(phase * 2) * 25
    hy = CY + math.sin(phase * 2) * 20
    canvas.create_oval(hx-28, hy-28, hx+28, hy+28, fill="#ffffff",
                       outline="", tags="dynamic")

    # Moving charged particles
    for p in particles:
        p[0] += 0.012 * p[2]
        a, rr, speed = p
        x = CX + math.cos(a + phase * .25) * rr
        y = CY + math.sin(a + phase * .25) * rr * .62
        canvas.create_oval(x-2, y-2, x+2, y+2, fill="#8cecff",
                           outline="", tags="dynamic")

    # Labels
    canvas.create_text(35, H-75, anchor="w", text="MAGNETIC FIELD", fill="#5e8bd5",
                       font=("Segoe UI", 9, "bold"), tags="dynamic")
    canvas.create_text(35, H-54, anchor="w", text="PULSAR BEAMS", fill="#65dfff",
                       font=("Segoe UI", 9, "bold"), tags="dynamic")
    canvas.create_text(W-35, H-54, anchor="e",
                       text="Conceptual visualisation — not to scale",
                       fill="#71809f", font=("Segoe UI", 9), tags="dynamic")

    phase += 0.035
    root.after(30, draw)

draw()
root.mainloop()
