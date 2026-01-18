import tkinter as tk
import turtle


# ================= L-SYSTEM ENGINE =================

def expand_lsystem(axiom, rules, iterations):
    """
    Expands the L-system using parallel rewriting
    """
    current = axiom
    for _ in range(iterations):
        next_string = ""
        for ch in current:
            next_string += rules.get(ch, ch)
        current = next_string
    return current


# ================= TURTLE DRAWING =================

def draw_lsystem(t, instructions, angle, step):
    """
    Draws the expanded L-system using turtle graphics
    """
    stack = []
    length = len(instructions)

    for i, cmd in enumerate(instructions):
        # Gradient color effect
        t.pencolor(i / length, 0.6, 1 - i / length)

        if cmd == "F":
            t.forward(step)

        elif cmd == "+":
            t.right(angle)

        elif cmd == "-":
            t.left(angle)

        elif cmd == "[":
            stack.append((t.position(), t.heading()))

        elif cmd == "]":
            pos, heading = stack.pop()
            t.penup()
            t.goto(pos)
            t.setheading(heading)
            t.pendown()


# ================= GENERATE BUTTON =================

def generate():
    # Reset screen rendering
    screen.tracer(0, 0)

    t.clear()
    t.penup()

    # Start from bottom center
    t.goto(0, -250)
    t.setheading(90)
    t.pendown()

    # Read inputs
    axiom = axiom_entry.get()
    angle = float(angle_entry.get())
    iterations = int(iter_entry.get())

    # Parse rules
    rules = {}
    raw_rules = rules_entry.get().split(",")

    for rule in raw_rules:
        if "=" in rule:
            key, value = rule.split("=")
            rules[key.strip()] = value.strip()

    # Expand and draw
    final_string = expand_lsystem(axiom, rules, iterations)
    draw_lsystem(t, final_string, angle, step=8)

    screen.update()


# ================= GUI SETUP =================

root = tk.Tk()
root.title("L-System Fractal Architect")

# ---- Control Panel ----
controls = tk.Frame(root, padx=10, pady=10)
controls.pack(side=tk.LEFT, fill=tk.Y)

tk.Label(controls, text="Axiom").pack(anchor="w")
axiom_entry = tk.Entry(controls, width=20)
axiom_entry.insert(0, "F")
axiom_entry.pack()

tk.Label(controls, text="Rules (F=F+F-F)").pack(anchor="w", pady=(10, 0))
rules_entry = tk.Entry(controls, width=20)
rules_entry.insert(0, "F=F+F-F")
rules_entry.pack()

tk.Label(controls, text="Angle").pack(anchor="w", pady=(10, 0))
angle_entry = tk.Entry(controls, width=20)
angle_entry.insert(0, "90")
angle_entry.pack()

tk.Label(controls, text="Iterations").pack(anchor="w", pady=(10, 0))
iter_entry = tk.Entry(controls, width=20)
iter_entry.insert(0, "4")
iter_entry.pack()

tk.Button(controls, text="Generate", command=generate).pack(pady=15)

# ---- Drawing Canvas ----
canvas = tk.Canvas(root, width=600, height=600)
canvas.pack(side=tk.RIGHT)

screen = turtle.TurtleScreen(canvas)
screen.colormode(1.0)
screen.tracer(0, 0)

t = turtle.RawTurtle(screen)
t.hideturtle()
t.speed(0)

root.mainloop()
