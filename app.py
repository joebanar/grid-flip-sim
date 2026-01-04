import tkinter as tk
import threading
import time

from simulation import GridSimulation
from constants import CELL_SIZE, DEFAULT_COLOR_1, DEFAULT_COLOR_2


class App:
    def __init__(self, root):
        self.root = root
        self.running = False

        self.build_controls()
        self.canvas = tk.Canvas(root)
        self.canvas.pack()

    def build_controls(self):
        frame = tk.Frame(self.root)
        frame.pack()

        self.x_entry = self.make_entry(frame, "Size X", "50")
        self.y_entry = self.make_entry(frame, "Size Y", "50")
        self.chance_entry = self.make_entry(frame, "Chance to Flip (%)", "30")
        self.cooldown_entry = self.make_entry(frame, "Flip Cooldown (s)", "1")
        self.gen_len_entry = self.make_entry(frame, "Generation Length (s)", "0.5")

        tk.Button(frame, text="Start", command=self.start).grid(row=5, column=0)
        tk.Button(frame, text="Stop", command=self.stop).grid(row=5, column=1)

    def make_entry(self, parent, label, default):
        row = parent.grid_size()[1]
        tk.Label(parent, text=label).grid(row=row, column=0)
        entry = tk.Entry(parent)
        entry.insert(0, default)
        entry.grid(row=row, column=1)
        return entry

    def start(self):
        if self.running:
            return

        width = int(self.x_entry.get())
        height = int(self.y_entry.get())
        chance = float(self.chance_entry.get()) / 100.0
        cooldown = float(self.cooldown_entry.get())
        gen_len = float(self.gen_len_entry.get())

        self.sim = GridSimulation(width, height, chance, cooldown)
        self.sim.seed_center()

        self.canvas.config(
            width=width * CELL_SIZE,
            height=height * CELL_SIZE
        )

        self.running = True
        threading.Thread(
            target=self.loop,
            args=(gen_len,),
            daemon=True
        ).start()

    def stop(self):
        self.running = False

    def loop(self, gen_len):
        while self.running:
            self.sim.step()
            self.draw()
            time.sleep(gen_len)

    def draw(self):
        self.canvas.delete("all")

        for y, row in enumerate(self.sim.grid):
            for x, cell in enumerate(row):
                color = DEFAULT_COLOR_1 if cell.state == 0 else DEFAULT_COLOR_2
                self.canvas.create_rectangle(
                    x * CELL_SIZE,
                    y * CELL_SIZE,
                    (x + 1) * CELL_SIZE,
                    (y + 1) * CELL_SIZE,
                    fill=color,
                    outline=""
                )
