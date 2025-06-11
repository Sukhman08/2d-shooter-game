import pygame

# Screen dimensions (assuming these are defined in main.py or a config file)
SCREEN_WIDTH = 480
SCREEN_HEIGHT = 800

# Colors
WHITE = (255, 255, 255)
RED = (255, 0, 0)

class Player(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        # Create a simple player image (a white triangle)
        self.image = pygame.Surface([30, 30], pygame.SRCALPHA)
        pygame.draw.polygon(self.image, WHITE, [(0, 30), (15, 0), (30, 30)])

        self.rect = self.image.get_rect()
        self.rect.centerx = SCREEN_WIDTH // 2
        self.rect.bottom = SCREEN_HEIGHT - 20
        self.speed_x = 0
        self.speed_y = 0 # For potential vertical movement
        self.movement_speed = 5 # Pixels per frame

    def update(self):
        # Movement
        self.rect.x += self.speed_x
        self.rect.y += self.speed_y

        # Keep player within screen bounds
        if self.rect.left < 0:
            self.rect.left = 0
        if self.rect.right > SCREEN_WIDTH:
            self.rect.right = SCREEN_WIDTH
        if self.rect.top < 0:
            self.rect.top = 0
        if self.rect.bottom > SCREEN_HEIGHT:
            self.rect.bottom = SCREEN_HEIGHT

        # Reset speed for next frame input after applying it once
        # self.speed_x = 0 # This should be reset after input is processed in main loop
        # self.speed_y = 0 # This should be reset after input is processed in main loop

    def move_left(self):
        self.rect.x -= self.movement_speed
        if self.rect.left < 0:
            self.rect.left = 0

    def move_right(self):
        self.rect.x += self.movement_speed
        if self.rect.right > SCREEN_WIDTH:
            self.rect.right = SCREEN_WIDTH

    def move_up(self):
        self.rect.y -= self.movement_speed
        if self.rect.top < 0:
            self.rect.top = 0

    def move_down(self):
        self.rect.y += self.movement_speed
        if self.rect.bottom > SCREEN_HEIGHT:
            self.rect.bottom = SCREEN_HEIGHT

    def shoot(self, all_sprites_group, bullets_group):
        bullet = Bullet(self.rect.centerx, self.rect.top)
        all_sprites_group.add(bullet) # Ensure bullet is added to all_sprites for rendering and updates
        bullets_group.add(bullet) # Add to bullets group for collision detection or specific bullet logic

class Bullet(pygame.sprite.Sprite):
    def __init__(self, x, y):
        super().__init__()
        self.image = pygame.Surface([5, 10])
        self.image.fill(RED)
        self.rect = self.image.get_rect()
        self.rect.centerx = x
        self.rect.bottom = y
        self.speed_y = -10  # Shoots upwards

    def update(self):
        self.rect.y += self.speed_y
        # Remove bullet if it goes off-screen (top)
        if self.rect.bottom < 0:
            self.kill()
