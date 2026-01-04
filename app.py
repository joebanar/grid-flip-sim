import pygame
from simulation import GridSimulation
from constants import *
from config import SimulationConfig

class App:
    def __init__(self, config: SimulationConfig):
        self.config = config
        self.running = True
        self.generations = 0
        self.last_generation_time = 0.0

        self.screen = pygame.display.set_mode((
            config.size_x * CELL_SIZE,
            config.size_y * CELL_SIZE
        ))
        pygame.display.set_caption("Grid Flip Simulation")

        self.clock = pygame.time.Clock()

        self.sim = GridSimulation(
            config.size_x,
            config.size_y,
            config.flip_chance,
            config.flip_cooldown
        )

        self.seed_start()

    def seed_start(self):
        if self.config.beginning_position == "center":
            self.sim.seed_center()
        # edge/random can be added next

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

        if now - self.last_generation_time >= self.config.generation_length:
            self.sim.step()
            self.last_generation_time = now
            self.generations += 1

            if (
                self.config.max_generations is not None
                and self.generations >= self.config.max_generations
            ):
                self.running = False

    def draw(self):
        for y, row in enumerate(self.sim.grid):
            for x, cell in enumerate(row):
                color = (
                    self.config.color_1
                    if cell.state == 0
                    else self.config.color_2
                )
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
