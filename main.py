import pygame
from config_screen import ConfigScreen
from app import App

def main():
    pygame.init()
    screen = pygame.display.set_mode((700, 450))

    config = ConfigScreen(screen).run()
    if config is None:
        pygame.quit()
        return

    App(config).run()

if __name__ == "__main__":
    main()
