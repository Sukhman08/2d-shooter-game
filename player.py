import pygame

from settings import (
    BULLET_SIZE,
    BULLET_SPEED,
    PLAYER_BOTTOM_MARGIN,
    PLAYER_SIZE,
    PLAYER_SPEED,
    RED,
    SCREEN_HEIGHT,
    SCREEN_WIDTH,
    WHITE,
)


class Player(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        width, height = PLAYER_SIZE
        self.image = pygame.Surface(PLAYER_SIZE, pygame.SRCALPHA)
        pygame.draw.polygon(
            self.image, WHITE, [(0, height), (width // 2, 0), (width, height)]
        )

        self.rect = self.image.get_rect()
        self.movement_speed = PLAYER_SPEED
        self._pos = pygame.Vector2()
        self.reset()

    def reset(self):
        """Return the player to the starting position."""
        self.rect.centerx = SCREEN_WIDTH // 2
        self.rect.bottom = SCREEN_HEIGHT - PLAYER_BOTTOM_MARGIN
        self._pos.update(self.rect.topleft)

    def move(self, dx, dy):
        """Move by direction vector (dx, dy), normalized so diagonals match axis speed."""
        if dx == 0 and dy == 0:
            return
        if round(self._pos.x) != self.rect.x or round(self._pos.y) != self.rect.y:
            self._pos.update(self.rect.topleft)

        step = pygame.Vector2(dx, dy).normalize() * self.movement_speed
        self._pos += step
        self.rect.topleft = (round(self._pos.x), round(self._pos.y))
        self.clamp_to_screen()

    def clamp_to_screen(self):
        """Keep the player inside the screen boundaries."""
        if self.rect.left < 0:
            self.rect.left = 0
            self._pos.x = float(self.rect.x)
        elif self.rect.right > SCREEN_WIDTH:
            self.rect.right = SCREEN_WIDTH
            self._pos.x = float(self.rect.x)

        if self.rect.top < 0:
            self.rect.top = 0
            self._pos.y = float(self.rect.y)
        elif self.rect.bottom > SCREEN_HEIGHT:
            self.rect.bottom = SCREEN_HEIGHT
            self._pos.y = float(self.rect.y)

    def update(self):
        self.clamp_to_screen()

    def shoot(self, all_sprites_group, bullets_group):
        bullet = Bullet(self.rect.centerx, self.rect.top)
        all_sprites_group.add(bullet)
        bullets_group.add(bullet)


class Bullet(pygame.sprite.Sprite):
    def __init__(self, x, y):
        super().__init__()
        self.image = pygame.Surface(BULLET_SIZE)
        self.image.fill(RED)
        self.rect = self.image.get_rect()
        self.rect.centerx = x
        self.rect.bottom = y
        self.speed_y = BULLET_SPEED

    def update(self):
        self.rect.y += self.speed_y
        if self.rect.bottom < 0:
            self.kill()
