from dataclasses import dataclass

@dataclass
class Cell:
    state: int = 0  # 0 = Color 1, 1 = Color 2
    cooldown_until: float = 0.0