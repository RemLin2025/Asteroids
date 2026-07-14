import pygame
from constants import *
from logger import log_state

def main():
    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    print(f"Screen width: {SCREEN_WIDTH}\nScreen height: {SCREEN_HEIGHT}")
   
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    while True:
        if event.type == pygame.QUIT():
            return
        log_state()
        for event in pygame.event.get():
            pass
        screen.fill("black")
        pygame.display.flip()

if __name__ == "__main__":
    main()
