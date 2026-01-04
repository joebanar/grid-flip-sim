try:
    import pygame
except ImportError as e:
    raise ImportError("pygame is not installed. Install it with: pip install pygame") from e

from simulation import GridSimulation
from constants import CELL_SIZE, COLOR_1, COLOR_2, FPS

class App:
    def __init__(self):
        # ---- Configuration (temporary hardcoded UI) ----
        self.grid_width = 80
        self.grid_height = 60
        self.flip_chance = 0.3
        self.flip_cooldown = 1.0
        self.generation_length = 0.5

        self.running = True
        self.last_generation_time = 0.0

        pygame.init()

        self.screen = pygame.display.set_mode((
            self.grid_width * CELL_SIZE,
            self.grid_height * CELL_SIZE
        ))
        pygame.display.set_caption("Grid Flip Simulation")

        self.clock = pygame.time.Clock()

        self.sim = GridSimulation(
            self.grid_width,
            self.grid_height,
            self.flip_chance,
            self.flip_cooldown
        )
        self.sim.seed_center()

    def run(self):
        while self.running:
            self.handle_events()
            self.update()
            self.draw()
            self.clock.tick(FPS)

        pygame.quit()

    def handle_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False

            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    self.running = False

    def update(self):
        now = pygame.time.get_ticks() / 1000.0

        if now - self.last_generation_time >= self.generation_length:
            self.sim.step()
            self.last_generation_time = now

    def draw(self):
        self.screen.fill((30, 30, 30))

        for y, row in enumerate(self.sim.grid):
            for x, cell in enumerate(row):
                color = COLOR_1 if cell.state == 0 else COLOR_2
                pygame.draw.rect(
                    self.screen,
                    color,
                    (
                        x * CELL_SIZE,
                        y * CELL_SIZE,
                        CELL_SIZE,
                        CELL_SIZE
                    )
                )

        pygame.display.flip()
