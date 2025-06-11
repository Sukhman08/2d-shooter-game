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
WHITE = (255, 255, 255)
GREY = (128, 128, 128, 180) # Semi-transparent grey for buttons
DARK_GREY = (100, 100, 100, 220) # Darker grey for pressed state
BUTTON_ICON_COLOR = WHITE

# On-screen Button Definitions
buttons = []

# Movement Buttons (Bottom-Left)
BTN_SIZE_MOVE = 50
BTN_PADDING = 10
BTN_MARGIN_BOTTOM = 20 # Margin from screen bottom to the bottom of the Down button
BTN_MARGIN_LEFT = 20   # Margin from screen left to the left of the Left button

# Define coordinates for the D-pad based on a "cross" layout
# The Down button is the lowest element. Its bottom edge is BTN_MARGIN_BOTTOM from screen bottom.
# The Left button is the left-most element. Its left edge is BTN_MARGIN_LEFT from screen left.

# Down Button position
# Its left edge must allow space for the Left button to its left.
down_button_x_left = BTN_MARGIN_LEFT + BTN_SIZE_MOVE + BTN_PADDING
down_button_y_top = SCREEN_HEIGHT - BTN_MARGIN_BOTTOM - BTN_SIZE_MOVE

down_button_rect = pygame.Rect(
    down_button_x_left,
    down_button_y_top,
    BTN_SIZE_MOVE,
    BTN_SIZE_MOVE
)
buttons.append({
    'rect': down_button_rect,
    'label': 'DOWN',
    'action': 'move_down',
    'default_color': GREY,
    'pressed_color': DARK_GREY,
    'icon_color': BUTTON_ICON_COLOR,
    'is_pressed': False
})

# Up Button: Directly above the Down button
up_button_rect = pygame.Rect(
    down_button_rect.left, # Same x as Down button
    down_button_rect.top - BTN_PADDING - BTN_SIZE_MOVE, # Above Down button
    BTN_SIZE_MOVE,
    BTN_SIZE_MOVE
)
buttons.append({
    'rect': up_button_rect,
    'label': 'UP',
    'action': 'move_up',
    'default_color': GREY,
    'pressed_color': DARK_GREY,
    'icon_color': BUTTON_ICON_COLOR,
    'is_pressed': False
})

# Left Button: To the left of the Down button
left_button_rect = pygame.Rect(
    down_button_rect.left - BTN_PADDING - BTN_SIZE_MOVE, # Left of Down button
    down_button_rect.top, # Same y as Down button
    BTN_SIZE_MOVE,
    BTN_SIZE_MOVE
)
buttons.append({
    'rect': left_button_rect,
    'label': 'LEFT',
    'action': 'move_left',
    'default_color': GREY,
    'pressed_color': DARK_GREY,
    'icon_color': BUTTON_ICON_COLOR,
    'is_pressed': False
})

# Right Button
right_button_rect = pygame.Rect(
    down_button_rect.right + BTN_PADDING,
    down_button_rect.top,
    BTN_SIZE_MOVE,
    BTN_SIZE_MOVE
)
buttons.append({
    'rect': right_button_rect,
    'label': 'RIGHT',
    'action': 'move_right',
    'default_color': GREY,
    'pressed_color': DARK_GREY,
    'icon_color': BUTTON_ICON_COLOR,
    'is_pressed': False
})


# Shoot Button (Bottom-Right)
BTN_SIZE_SHOOT = 70
BTN_MARGIN_RIGHT_SHOOT = 20
BTN_MARGIN_BOTTOM_SHOOT = 20

shoot_button_rect = pygame.Rect(
    SCREEN_WIDTH - BTN_MARGIN_RIGHT_SHOOT - BTN_SIZE_SHOOT,
    SCREEN_HEIGHT - BTN_MARGIN_BOTTOM_SHOOT - BTN_SIZE_SHOOT,
    BTN_SIZE_SHOOT,
    BTN_SIZE_SHOOT
)
buttons.append({
    'rect': shoot_button_rect,
    'label': 'SHOOT',
    'action': 'shoot',
    'default_color': GREY,
    'pressed_color': DARK_GREY,
    'icon_color': BUTTON_ICON_COLOR,
    'is_pressed': False
})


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
active_touches = {} # To track active touches/mouse presses on buttons

# Helper function to display score
def display_score(surface, current_score, font_size=30, color=(255, 255, 255), top_left=(10,10)):
    font = pygame.font.SysFont(None, font_size) # Use a default system font
    score_text = f"Score: {current_score}"
    text_surface = font.render(score_text, True, color)
    text_rect = text_surface.get_rect(topleft=top_left)
    surface.blit(text_surface, text_rect)

# Function to draw on-screen buttons
def draw_buttons(surface, button_list):
    btn_font = pygame.font.SysFont(None, 24) # Font for button labels

    for button_data in button_list:
        # Determine color based on pressed state
        color_to_use = button_data['pressed_color'] if button_data.get('is_pressed') else button_data['default_color']

        # Draw button background
        temp_surface = pygame.Surface(button_data['rect'].size, pygame.SRCALPHA)
        temp_surface.fill(color_to_use) # Use the determined color
        surface.blit(temp_surface, button_data['rect'].topleft)

        # Draw icon or label
        label = button_data['label']
        rect = button_data['rect']
        icon_color = button_data['icon_color']

        if label == 'UP':
            pygame.draw.polygon(surface, icon_color, [
                (rect.centerx, rect.top + 10),
                (rect.left + 10, rect.bottom - 10),
                (rect.right - 10, rect.bottom - 10)
            ])
        elif label == 'DOWN':
            pygame.draw.polygon(surface, icon_color, [
                (rect.centerx, rect.bottom - 10),
                (rect.left + 10, rect.top + 10),
                (rect.right - 10, rect.top + 10)
            ])
        elif label == 'LEFT':
            pygame.draw.polygon(surface, icon_color, [
                (rect.left + 10, rect.centery),
                (rect.right - 10, rect.top + 10),
                (rect.right - 10, rect.bottom - 10)
            ])
        elif label == 'RIGHT':
            pygame.draw.polygon(surface, icon_color, [
                (rect.right - 10, rect.centery),
                (rect.left + 10, rect.top + 10),
                (rect.left + 10, rect.bottom - 10)
            ])
        elif label == 'SHOOT':
            pygame.draw.circle(surface, icon_color, rect.center, int(BTN_SIZE_SHOOT * 0.3))
        else: # Fallback to text label if no icon defined
            label_surface = btn_font.render(label, True, icon_color)
            label_rect = label_surface.get_rect(center=rect.center)
            surface.blit(label_surface, label_rect)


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
            if event.type == pygame.KEYDOWN: # Keyboard input
                if event.key == pygame.K_SPACE:
                    if player.alive(): # Check if player exists
                        player.shoot(all_sprites, bullets)

            elif event.type == pygame.MOUSEBUTTONDOWN:
                # Using event.button to simulate touch ID for simplicity.
                # Real touch events would use event.finger_id.
                touch_id = event.button
                for btn in buttons:
                    if btn['rect'].collidepoint(event.pos):
                        btn['is_pressed'] = True
                        active_touches[touch_id] = btn # Store the whole button dict
                        if btn['action'] == 'shoot':
                            if player.alive(): # Check if player exists
                                player.shoot(all_sprites, bullets)
                        break # Stop checking other buttons for this touch

            elif event.type == pygame.MOUSEBUTTONUP:
                touch_id = event.button
                if touch_id in active_touches:
                    pressed_button = active_touches.pop(touch_id)
                    pressed_button['is_pressed'] = False # Mark specific button as not pressed
                else: # Fallback if touch_id was not registered (e.g. mouse up outside button)
                    for btn in buttons: # Ensure all buttons are marked not pressed
                        btn['is_pressed'] = False

            elif event.type == ADD_ENEMY_EVENT: # Check for the custom enemy spawn event
                new_enemy = Enemy()
                all_sprites.add(new_enemy)
                enemies_group.add(new_enemy)

    if not game_over: # Only process movement if not game over
        # Keyboard movement (existing)
        keys = pygame.key.get_pressed()
        if player.alive(): # Ensure player is alive for keyboard controls
            if keys[pygame.K_LEFT]:
                player.move_left()
            if keys[pygame.K_RIGHT]:
                player.move_right()
            if keys[pygame.K_UP]:
                player.move_up()
            if keys[pygame.K_DOWN]:
                player.move_down()

        # On-screen button continuous actions (movement)
        if player.alive(): # Ensure player is alive for button controls
            for btn in buttons:
                if btn.get('is_pressed'): # Check if button is pressed
                    action = btn.get('action')
                    if action == 'move_left':
                        player.move_left()
                    elif action == 'move_right':
                        player.move_right()
                    elif action == 'move_up':
                        player.move_up()
                    elif action == 'move_down':
                        player.move_down()
                    # 'shoot' action is event-driven (on MOUSEBUTTONDOWN)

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

    draw_buttons(screen, buttons) # Draw on-screen buttons

    pygame.display.flip()  # Update the full display

# Quit Pygame
pygame.quit()
