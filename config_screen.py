import pygame
from config import SimulationConfig
from constants import *

# ---- Layout constants ----
LABEL_X = 60
INPUT_X = 420
ROW_START_Y = 90
ROW_SPACING = 40


class TextInput:
    def __init__(self, rect, text, is_float=False, allow_empty=False):
        self.rect = pygame.Rect(rect)
        self.text = text
        self.active = False
        self.is_float = is_float
        self.allow_empty = allow_empty
        self.valid = True

    def handle_event(self, event):
        if event.type == pygame.MOUSEBUTTONDOWN:
            self.active = self.rect.collidepoint(event.pos)

        if self.active and event.type == pygame.KEYDOWN:
            if event.key == pygame.K_BACKSPACE:
                self.text = self.text[:-1]
            elif event.unicode.isprintable():
                self.text += event.unicode

            self.validate()

    def validate(self):
        """Validate input: numeric (int or float), optionally empty."""
        if self.allow_empty and self.text.strip() == "":
            self.valid = True
            return

        try:
            if self.is_float:
                float(self.text)
            else:
                int(self.text)
            self.valid = True
        except ValueError:
            self.valid = False

    def draw(self, screen, font):
        # Outline red if invalid
        outline_color = WHITE if self.active else (WHITE if self.valid else (220, 50, 50))
        pygame.draw.rect(screen, outline_color, self.rect, 2)

        # Render text
        surf = font.render(self.text, True, WHITE)
        screen.blit(surf, (self.rect.x + 6, self.rect.y + 6))


class Button:
    def __init__(self, rect, label):
        self.rect = pygame.Rect(rect)
        self.label = label

    def clicked(self, event):
        return (
            event.type == pygame.MOUSEBUTTONDOWN
            and self.rect.collidepoint(event.pos)
        )

    def draw(self, screen, font):
        pygame.draw.rect(screen, GRAY, self.rect)
        txt = font.render(self.label, True, BLACK)
        screen.blit(
            txt,
            txt.get_rect(center=self.rect.center)
        )


class ConfigScreen:
    def __init__(self, screen):
        self.screen = screen
        self.font = pygame.font.SysFont(None, 28)
        self.big_font = pygame.font.SysFont(None, 36)

        # ---- Text Inputs ----
        self.inputs = {
            "size_x": TextInput((INPUT_X, ROW_START_Y + 0 * ROW_SPACING, 120, 30), "80"),
            "size_y": TextInput((INPUT_X, ROW_START_Y + 1 * ROW_SPACING, 120, 30), "60"),
            "flip_chance": TextInput((INPUT_X, ROW_START_Y + 2 * ROW_SPACING, 120, 30), "30", is_float=True),
            "flip_cooldown": TextInput((INPUT_X, ROW_START_Y + 3 * ROW_SPACING, 120, 30), "1.0", is_float=True),
            "generation_length": TextInput((INPUT_X, ROW_START_Y + 4 * ROW_SPACING, 120, 30), "0.5", is_float=True),
            "max_generations": TextInput((INPUT_X, ROW_START_Y + 5 * ROW_SPACING, 120, 30), "", is_float=False, allow_empty=True),
        }

        # ---- Other options ----
        self.beginning_position = "center"

        self.start_button = Button(
            (250, ROW_START_Y + 7 * ROW_SPACING, 200, 50),
            "Start Simulation"
        )

    def run(self):
        clock = pygame.time.Clock()

        while True:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    return None

                # Handle input events
                for inp in self.inputs.values():
                    inp.handle_event(event)

                # Handle Start button
                if self.start_button.clicked(event):
                    if all(inp.valid for inp in self.inputs.values()):
                        # All inputs valid, build config and return
                        return self.build_config()
                    else:
                        # Invalid input detected
                        print("Invalid input detected! Please fix highlighted fields.")

            self.draw()
            clock.tick(FPS)

    def build_config(self):
        return SimulationConfig(
            size_x=int(self.inputs["size_x"].text),
            size_y=int(self.inputs["size_y"].text),
            color_1=BLACK,
            color_2=RED,
            flip_chance=float(self.inputs["flip_chance"].text) / 100.0,
            flip_cooldown=float(self.inputs["flip_cooldown"].text),
            generation_length=float(self.inputs["generation_length"].text),
            max_generations=(
                int(self.inputs["max_generations"].text)
                if self.inputs["max_generations"].text
                else None
            ),
            beginning_position=self.beginning_position,
        )

    def draw(self):
        self.screen.fill(DARK_GRAY)

        # ---- Title ----
        title = self.big_font.render(
            "Simulation Configuration",
            True,
            WHITE
        )
        self.screen.blit(title, (180, 20))

        # ---- Labels ----
        labels = [
            "Size X",
            "Size Y",
            "Flip Chance (%)",
            "Flip Cooldown (seconds)",
            "Generation Length (seconds)",
            "Max Generations (blank = infinite)",
        ]

        for i, label in enumerate(labels):
            txt = self.font.render(label, True, WHITE)
            self.screen.blit(
                txt,
                (LABEL_X, ROW_START_Y + i * ROW_SPACING + 6)
            )

        # ---- Inputs ----
        for inp in self.inputs.values():
            inp.draw(self.screen, self.font)

        # ---- Start button ----
        self.start_button.draw(self.screen, self.font)

        pygame.display.flip()
