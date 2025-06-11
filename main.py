import pygame
from player import Player, Bullet # Import Player and Bullet
from enemy import Enemy # Import Enemy

# Initialize Pygame
pygame.init()

# Screen dimensions
SCREEN_WIDTH = 480
SCREEN_HEIGHT = 800
SCREEN_SIZE = (SCREEN_WIDTH, SCREEN_HEIGHT)

# Colors
BLACK = (0, 0, 0)
# WHITE = (255, 255, 255) # Defined in player.py, but good to have here if needed

# Create the screen
screen = pygame.display.set_mode(SCREEN_SIZE)
pygame.display.set_caption("Falling Blocks Game")

# Sprite Groups
all_sprites = pygame.sprite.Group()
bullets = pygame.sprite.Group()
enemies_group = pygame.sprite.Group() # Create enemies group

# Create Player instance
player = Player()
all_sprites.add(player)

# Clock for controlling FPS
clock = pygame.time.Clock()

# Custom Timer Event for Spawning Enemies
ADD_ENEMY_EVENT = pygame.USEREVENT + 1
pygame.time.set_timer(ADD_ENEMY_EVENT, 1000) # Spawn an enemy every 1000 ms (1 second)

# Game state
game_over = False
score = 0 # Initialize score

# Helper function to display score
def display_score(surface, current_score, font_size=30, color=(255, 255, 255), top_left=(10,10)):
    font = pygame.font.SysFont(None, font_size)
    score_text = f"Score: {current_score}"
    text_surface = font.render(score_text, True, color)
    text_rect = text_surface.get_rect(topleft=top_left)
    surface.blit(text_surface, text_rect)

# Game loop
running = True
while running:
    # Keep loop running at the right speed
    clock.tick(60) # 60 FPS

    # Event handling
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if not game_over: # Only process game input if not game over
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE:
                    player.shoot(all_sprites, bullets)
            elif event.type == ADD_ENEMY_EVENT: # Check for the custom enemy spawn event
                new_enemy = Enemy()
                all_sprites.add(new_enemy)
                enemies_group.add(new_enemy)

    if not game_over: # Only process movement if not game over
        # Get pressed keys for continuous movement
        keys = pygame.key.get_pressed()
        if keys[pygame.K_LEFT]:
            player.move_left()
        if keys[pygame.K_RIGHT]:
            player.move_right()
        if keys[pygame.K_UP]:
            player.move_up()
        if keys[pygame.K_DOWN]:
            player.move_down()

    # Update
    if not game_over:
        all_sprites.update() # Calls update() on every sprite in the group

        # Collision detection: Bullets hitting Enemies
        # pygame.sprite.groupcollide(group1, group2, dokill1, dokill2)
        # dokill1: if True, sprites from group1 that collide are removed from all their groups.
        # dokill2: if True, sprites from group2 that collide are removed from all their groups.
        hits_bullet_enemy = pygame.sprite.groupcollide(bullets, enemies_group, True, True)
        for enemy_hit in hits_bullet_enemy: # Iterate through keys (enemies hit)
            score += 1 # Increment score for each enemy hit
            # You could also access hits_bullet_enemy[enemy_hit] which is a list of bullets that hit that enemy

        # Collision detection: Player hitting Enemies
        # pygame.sprite.spritecollide(sprite, group, dokill)
        # dokill: if True, sprites from the group that collide are removed from all their groups.
        hits_player_enemy = pygame.sprite.spritecollide(player, enemies_group, True) # Enemies are killed on collision
        if hits_player_enemy:
            player.kill() # Remove the player sprite
            game_over = True # Set game over state

    # Rendering
    screen.fill(BLACK)  # Fill the screen with black
    all_sprites.draw(screen) # Draw all sprites

    display_score(screen, score) # Display current score

    if game_over:
        # Display Game Over message
        font = pygame.font.SysFont(None, 75) # Use a default system font
        game_over_text_surface = font.render("Game Over", True, (255, 0, 0)) # Red color
        game_over_text_rect = game_over_text_surface.get_rect(center=(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2 - 40)) # Position above final score
        screen.blit(game_over_text_surface, game_over_text_rect)

        # Display Final Score
        final_score_font = pygame.font.SysFont(None, 50)
        final_score_text = f"Final Score: {score}"
        final_score_surface = final_score_font.render(final_score_text, True, (255, 255, 255)) # White color
        final_score_rect = final_score_surface.get_rect(center=(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2 + 20)) # Position below "Game Over"
        screen.blit(final_score_surface, final_score_rect)


    pygame.display.flip()  # Update the full display

# Quit Pygame
pygame.quit()
