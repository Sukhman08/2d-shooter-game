import pygame
import random

# Screen dimensions (assuming these are defined in main.py or a config file)
SCREEN_WIDTH = 480
SCREEN_HEIGHT = 800 # Not strictly needed here for enemy init, but good for reference
ENEMY_SIZE = (30, 30) # Define enemy size

# Colors
RED = (255, 0, 0)

class Enemy(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.image = pygame.Surface(ENEMY_SIZE)
        self.image.fill(RED)
        self.rect = self.image.get_rect()
        self.rect.x = random.randint(0, SCREEN_WIDTH - ENEMY_SIZE[0])
        self.rect.y = random.randint(-100, -ENEMY_SIZE[1]) # Start off-screen at the top
        self.speed_y = random.randint(1, 3) # Random downward speed

    def update(self):
        self.rect.y += self.speed_y
        if self.rect.top > SCREEN_HEIGHT: # If enemy is below the bottom edge
            self.kill() # Remove the sprite from all groups it belongs to
