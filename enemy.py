import random

import pygame

from settings import (
    ENEMY_MAX_SPEED,
    ENEMY_MIN_SPEED,
    ENEMY_SIZE,
    RED,
    SCREEN_HEIGHT,
    SCREEN_WIDTH,
)


class Enemy(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.image = pygame.Surface(ENEMY_SIZE)
        self.image.fill(RED)
        self.rect = self.image.get_rect()
        self.rect.x = random.randint(0, SCREEN_WIDTH - ENEMY_SIZE[0])
        self.rect.y = random.randint(-100, -ENEMY_SIZE[1])
        self.speed_y = random.randint(ENEMY_MIN_SPEED, ENEMY_MAX_SPEED)

    def update(self):
        self.rect.y += self.speed_y
        if self.rect.top > SCREEN_HEIGHT:
            self.kill()
