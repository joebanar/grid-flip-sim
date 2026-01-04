import random
import time
from cell import Cell

class GridSimulation:
    def __init__(self, width, height, flip_chance, flip_cooldown):
        self.width = width
        self.height = height
        self.flip_chance = flip_chance
        self.flip_cooldown = flip_cooldown

        self.grid = [
            [Cell() for _ in range(width)]
            for _ in range(height)
        ]

    def seed_center(self):
        x = self.width // 2
        y = self.height // 2
        self.grid[y][x].state = 1

    def neighbors(self, x, y):
        for dx, dy in [(-1,0),(1,0),(0,-1),(0,1)]:
            nx, ny = x + dx, y + dy
            if 0 <= nx < self.width and 0 <= ny < self.height:
                yield self.grid[ny][nx]

    def step(self):
        now = time.time()
        to_flip = []

        for y in range(self.height):
            for x in range(self.width):
                cell = self.grid[y][x]

                if cell.state != 0:
                    continue

                if not any(n.state == 1 for n in self.neighbors(x, y)):
                    continue

                if now < cell.cooldown_until:
                    continue

                if random.random() < self.flip_chance:
                    to_flip.append(cell)
                else:
                    cell.cooldown_until = now + self.flip_cooldown

        for cell in to_flip:
            cell.state = 1
