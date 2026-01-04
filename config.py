from dataclasses import dataclass
from typing import Optional

@dataclass
class SimulationConfig:
    size_x: int
    size_y: int
    color_1: tuple
    color_2: tuple
    flip_chance: float
    flip_cooldown: float
    generation_length: float
    max_generations: Optional[int]  # None = infinite
    beginning_position: str         # "center", "edge", "random"
