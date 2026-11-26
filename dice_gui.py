import tkinter as tk
import random

# Pip positions on a 3x3 grid (row, col) for each die face
PIPS = {
    1: [(1, 1)],
    2: [(0, 0), (2, 2)],
    3: [(0, 0), (1, 1), (2, 2)],
    4: [(0, 0), (0, 2), (2, 0), (2, 2)],
    5: [(0, 0), (0, 2), (1, 1), (2, 0), (2, 2)],
    6: [(0, 0), (1, 0), (2, 0), (0, 2), (1, 2), (2, 2)],
}


class DiceGame:
    def __init__(self, root):
        self.root = root
        root.title("Dice Game")
        root.resizable(False, False)

        self.canvas = tk.Canvas(root, width=240, height=240, bg="#1e1e1e", highlightthickness=0)
        self.canvas.pack(padx=20, pady=(20, 10))

        self.result_label = tk.Label(root, text="Press Roll to start!", font=("Arial", 16), fg="white", bg="#1e1e1e")
        self.result_label.pack(pady=5)

        self.button = tk.Button(root, text="Roll the Die", font=("Arial", 14), command=self.roll)
        self.button.pack(pady=(5, 20))

        root.configure(bg="#1e1e1e")
        root.bind("<Return>", lambda e: self.roll())
        root.bind("<space>", lambda e: self.roll())

        self.draw_die(1)

    def rounded_rect(self, x1, y1, x2, y2, r=20, **kw):
        pts = [x1 + r, y1, x2 - r, y1, x2, y1, x2, y1 + r, x2, y2 - r, x2, y2,
               x2 - r, y2, x1 + r, y2, x1, y2, x1, y2 - r, x1, y1 + r, x1, y1]
        return self.canvas.create_polygon(pts, smooth=True, **kw)

    def draw_die(self, value, dx=0, dy=0):
        self.canvas.delete("all")
        size = 140
        left, top = 50 + dx, 50 + dy
        self.rounded_rect(left, top, left + size, top + size, fill="white", outline="#999", width=2)
        for row, col in PIPS[value]:
            cx = left + size * (0.2 + 0.3 * col)
            cy = top + size * (0.2 + 0.3 * row)
            self.canvas.create_oval(cx - 11, cy - 11, cx + 11, cy + 11, fill="black")

    def roll(self):
        if str(self.button["state"]) == "disabled":
            return
        self.button.config(state="disabled")
        self.result_label.config(text="Rolling...")
        self.animate(delay=40)

    def animate(self, delay):
        if delay < 300:
            # Shake the die and show a random face, slowing down each frame
            dx, dy = random.randint(-12, 12), random.randint(-12, 12)
            self.draw_die(random.randint(1, 6), dx, dy)
            self.root.after(delay, self.animate, int(delay * 1.18))
        else:
            result = random.randint(1, 6)
            self.draw_die(result)
            self.result_label.config(text=f"The die shows: {result}")
            self.button.config(state="normal", text="Roll Again")


root = tk.Tk()
DiceGame(root)
root.mainloop()
