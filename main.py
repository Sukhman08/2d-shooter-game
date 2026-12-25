import pygame

from enemy import Enemy
from player import Player
from settings import (
    BLACK,
    BTN_MARGIN_BOTTOM,
    BTN_MARGIN_BOTTOM_SHOOT,
    BTN_MARGIN_LEFT,
    BTN_MARGIN_RIGHT_SHOOT,
    BTN_PADDING,
    BTN_SIZE_MOVE,
    BTN_SIZE_SHOOT,
    BUTTON_ICON_COLOR,
    DARK_GREY,
    ENEMY_SPAWN_INTERVAL_MS,
    FPS,
    GREY,
    OVERLAY_BG,
    RED,
    RESTART_BTN_COLOR,
    RESTART_BTN_PRESSED_COLOR,
    SCREEN_HEIGHT,
    SCREEN_SIZE,
    SCREEN_WIDTH,
    WHITE,
    WINDOW_TITLE,
)

ADD_ENEMY_EVENT = pygame.USEREVENT + 1


def _make_button_surface(size, color):
    surface = pygame.Surface(size, pygame.SRCALPHA)
    surface.fill(color)
    return surface


def _build_button(rect, label, action, default_color=GREY, pressed_color=DARK_GREY):
    return {
        "rect": rect,
        "label": label,
        "action": action,
        "default_surface": _make_button_surface(rect.size, default_color),
        "pressed_surface": _make_button_surface(rect.size, pressed_color),
        "icon_color": BUTTON_ICON_COLOR,
        "is_pressed": False,
    }


def create_buttons():
    """Create on-screen D-pad and shoot button definitions with cached surfaces."""
    down_rect = pygame.Rect(
        BTN_MARGIN_LEFT + BTN_SIZE_MOVE + BTN_PADDING,
        SCREEN_HEIGHT - BTN_MARGIN_BOTTOM - BTN_SIZE_MOVE,
        BTN_SIZE_MOVE,
        BTN_SIZE_MOVE,
    )
    up_rect = pygame.Rect(
        down_rect.left,
        down_rect.top - BTN_PADDING - BTN_SIZE_MOVE,
        BTN_SIZE_MOVE,
        BTN_SIZE_MOVE,
    )
    left_rect = pygame.Rect(
        down_rect.left - BTN_PADDING - BTN_SIZE_MOVE,
        down_rect.top,
        BTN_SIZE_MOVE,
        BTN_SIZE_MOVE,
    )
    right_rect = pygame.Rect(
        down_rect.right + BTN_PADDING,
        down_rect.top,
        BTN_SIZE_MOVE,
        BTN_SIZE_MOVE,
    )
    shoot_rect = pygame.Rect(
        SCREEN_WIDTH - BTN_MARGIN_RIGHT_SHOOT - BTN_SIZE_SHOOT,
        SCREEN_HEIGHT - BTN_MARGIN_BOTTOM_SHOOT - BTN_SIZE_SHOOT,
        BTN_SIZE_SHOOT,
        BTN_SIZE_SHOOT,
    )

    return [
        _build_button(down_rect, "DOWN", "move_down"),
        _build_button(up_rect, "UP", "move_up"),
        _build_button(left_rect, "LEFT", "move_left"),
        _build_button(right_rect, "RIGHT", "move_right"),
        _build_button(shoot_rect, "SHOOT", "shoot"),
    ]


def create_restart_button():
    """Create the centered Restart button shown on the Game Over overlay."""
    rect = pygame.Rect(0, 0, 180, 52)
    rect.center = (SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 100)
    return _build_button(
        rect,
        "Restart",
        "restart",
        default_color=RESTART_BTN_COLOR,
        pressed_color=RESTART_BTN_PRESSED_COLOR,
    )


def draw_buttons(surface, button_list, fallback_font):
    """Draw on-screen controls using pre-rendered translucent surfaces."""
    for button_data in button_list:
        rect = button_data["rect"]
        bg_surface = (
            button_data["pressed_surface"]
            if button_data["is_pressed"]
            else button_data["default_surface"]
        )
        surface.blit(bg_surface, rect.topleft)

        label = button_data["label"]
        icon_color = button_data["icon_color"]

        if label == "UP":
            pygame.draw.polygon(
                surface,
                icon_color,
                [
                    (rect.centerx, rect.top + 10),
                    (rect.left + 10, rect.bottom - 10),
                    (rect.right - 10, rect.bottom - 10),
                ],
            )
        elif label == "DOWN":
            pygame.draw.polygon(
                surface,
                icon_color,
                [
                    (rect.centerx, rect.bottom - 10),
                    (rect.left + 10, rect.top + 10),
                    (rect.right - 10, rect.top + 10),
                ],
            )
        elif label == "LEFT":
            pygame.draw.polygon(
                surface,
                icon_color,
                [
                    (rect.left + 10, rect.centery),
                    (rect.right - 10, rect.top + 10),
                    (rect.right - 10, rect.bottom - 10),
                ],
            )
        elif label == "RIGHT":
            pygame.draw.polygon(
                surface,
                icon_color,
                [
                    (rect.right - 10, rect.centery),
                    (rect.left + 10, rect.top + 10),
                    (rect.left + 10, rect.bottom - 10),
                ],
            )
        elif label == "SHOOT":
            pygame.draw.circle(
                surface, icon_color, rect.center, int(BTN_SIZE_SHOOT * 0.3)
            )
        else:
            label_surface = fallback_font.render(label, True, icon_color)
            label_rect = label_surface.get_rect(center=rect.center)
            surface.blit(label_surface, label_rect)


class Game:
    def __init__(self, screen=None):
        if screen is None:
            pygame.display.set_caption(WINDOW_TITLE)
            self.screen = pygame.display.set_mode(SCREEN_SIZE)
        else:
            self.screen = screen

        self.clock = pygame.time.Clock()
        self.running = True
        self.game_over = False
        self.score = 0
        self.high_score = 0

        # Cached fonts and translucent surfaces
        self.fonts = {
            "score": pygame.font.SysFont(None, 30),
            "button": pygame.font.SysFont(None, 28),
            "game_over": pygame.font.SysFont(None, 72),
            "final_score": pygame.font.SysFont(None, 46),
            "high_score": pygame.font.SysFont(None, 34),
            "hint": pygame.font.SysFont(None, 24),
        }
        self.overlay_surface = _make_button_surface(SCREEN_SIZE, OVERLAY_BG)

        self.buttons = create_buttons()
        self.restart_button = create_restart_button()
        self.active_pointers = {}  # pointer_key -> button index

        self.all_sprites = pygame.sprite.Group()
        self.bullets = pygame.sprite.Group()
        self.enemies_group = pygame.sprite.Group()
        self.player = Player()

        self.reset_game()

    def _finger_to_screen(self, event):
        width, height = self.screen.get_size()
        return (int(event.x * width), int(event.y * height))

    def _find_button_index(self, pos):
        for idx, btn in enumerate(self.buttons):
            if btn["rect"].collidepoint(pos):
                return idx
        return None

    def _sync_button_states(self):
        pressed_indices = set(self.active_pointers.values())
        for idx, btn in enumerate(self.buttons):
            btn["is_pressed"] = idx in pressed_indices

    def _clear_input_states(self):
        self.active_pointers.clear()
        for btn in self.buttons:
            btn["is_pressed"] = False
        self.restart_button["is_pressed"] = False

    def _press_pointer(self, pointer_key, pos):
        idx = self._find_button_index(pos)
        if idx is None:
            return
        self.active_pointers[pointer_key] = idx
        self._sync_button_states()
        if self.buttons[idx]["action"] == "shoot" and self.player.alive():
            self.player.shoot(self.all_sprites, self.bullets)

    def _move_pointer(self, pointer_key, pos):
        if pointer_key not in self.active_pointers:
            return
        idx = self._find_button_index(pos)
        if idx is None:
            self.active_pointers.pop(pointer_key, None)
        else:
            self.active_pointers[pointer_key] = idx
        self._sync_button_states()

    def _release_pointer(self, pointer_key):
        if pointer_key in self.active_pointers:
            self.active_pointers.pop(pointer_key)
            self._sync_button_states()

    def reset_game(self):
        """Reset sprites, score, input state, and restart the enemy spawn timer."""
        self.all_sprites.empty()
        self.bullets.empty()
        self.enemies_group.empty()

        self.player.reset()
        self.all_sprites.add(self.player)

        self.score = 0
        self.game_over = False
        self._clear_input_states()
        pygame.time.set_timer(ADD_ENEMY_EVENT, ENEMY_SPAWN_INTERVAL_MS)

    def trigger_game_over(self):
        """Enter Game Over state, pause enemy spawning, and update session high score."""
        self.player.kill()
        self.game_over = True
        self.high_score = max(self.high_score, self.score)
        self._clear_input_states()
        pygame.time.set_timer(ADD_ENEMY_EVENT, 0)

    def handle_event(self, event):
        if event.type == pygame.QUIT:
            self.running = False
            return

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                self.running = False
                return
            if self.game_over:
                if event.key in (pygame.K_r, pygame.K_RETURN, pygame.K_KP_ENTER):
                    self.reset_game()
            elif event.key == pygame.K_SPACE and self.player.alive():
                self.player.shoot(self.all_sprites, self.bullets)
            return

        if event.type == pygame.MOUSEBUTTONDOWN:
            # Skip synthetic mouse events generated from touch on SDL2
            if getattr(event, "touch", False):
                return
            if self.game_over:
                if event.button == 1 and self.restart_button["rect"].collidepoint(
                    event.pos
                ):
                    self.restart_button["is_pressed"] = True
                    self.reset_game()
            else:
                self._press_pointer(("mouse", event.button), event.pos)
            return

        if event.type == pygame.MOUSEBUTTONUP:
            if getattr(event, "touch", False):
                return
            self._release_pointer(("mouse", event.button))
            return

        if event.type == pygame.FINGERDOWN:
            pos = self._finger_to_screen(event)
            if self.game_over:
                if self.restart_button["rect"].collidepoint(pos):
                    self.restart_button["is_pressed"] = True
                    self.reset_game()
            else:
                self._press_pointer(("finger", event.finger_id), pos)
            return

        if event.type == pygame.FINGERMOTION:
            if not self.game_over:
                pos = self._finger_to_screen(event)
                self._move_pointer(("finger", event.finger_id), pos)
            return

        if event.type == pygame.FINGERUP:
            self._release_pointer(("finger", event.finger_id))
            return

        if event.type == ADD_ENEMY_EVENT and not self.game_over:
            new_enemy = Enemy()
            self.all_sprites.add(new_enemy)
            self.enemies_group.add(new_enemy)

    def _get_move_direction(self):
        dx = 0
        dy = 0

        keys = pygame.key.get_pressed()
        if keys[pygame.K_LEFT]:
            dx -= 1
        if keys[pygame.K_RIGHT]:
            dx += 1
        if keys[pygame.K_UP]:
            dy -= 1
        if keys[pygame.K_DOWN]:
            dy += 1

        for btn in self.buttons:
            if not btn["is_pressed"]:
                continue
            action = btn["action"]
            if action == "move_left":
                dx -= 1
            elif action == "move_right":
                dx += 1
            elif action == "move_up":
                dy -= 1
            elif action == "move_down":
                dy += 1

        return dx, dy

    def update(self):
        if self.game_over:
            return

        if self.player.alive():
            dx, dy = self._get_move_direction()
            self.player.move(dx, dy)

        self.all_sprites.update()

        # Count every destroyed enemy (a bullet can overlap multiple enemies)
        hits_bullet_enemy = pygame.sprite.groupcollide(
            self.bullets, self.enemies_group, True, True
        )
        if hits_bullet_enemy:
            self.score += sum(len(enemies) for enemies in hits_bullet_enemy.values())
            self.high_score = max(self.high_score, self.score)

        hits_player_enemy = pygame.sprite.spritecollide(
            self.player, self.enemies_group, True
        )
        if hits_player_enemy:
            self.trigger_game_over()

    def _draw_hud(self):
        score_surface = self.fonts["score"].render(
            f"Score: {self.score}", True, WHITE
        )
        self.screen.blit(score_surface, (10, 10))

        if self.high_score > 0:
            best_surface = self.fonts["score"].render(
                f"Best: {self.high_score}", True, WHITE
            )
            best_rect = best_surface.get_rect(topright=(SCREEN_WIDTH - 10, 10))
            self.screen.blit(best_surface, best_rect)

    def _draw_game_over_overlay(self):
        self.screen.blit(self.overlay_surface, (0, 0))

        game_over_surface = self.fonts["game_over"].render("Game Over", True, RED)
        game_over_rect = game_over_surface.get_rect(
            center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 - 70)
        )
        self.screen.blit(game_over_surface, game_over_rect)

        final_score_surface = self.fonts["final_score"].render(
            f"Final Score: {self.score}", True, WHITE
        )
        final_score_rect = final_score_surface.get_rect(
            center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 - 5)
        )
        self.screen.blit(final_score_surface, final_score_rect)

        high_score_surface = self.fonts["high_score"].render(
            f"High Score: {self.high_score}", True, WHITE
        )
        high_score_rect = high_score_surface.get_rect(
            center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 38)
        )
        self.screen.blit(high_score_surface, high_score_rect)

        restart_rect = self.restart_button["rect"]
        restart_bg = (
            self.restart_button["pressed_surface"]
            if self.restart_button["is_pressed"]
            else self.restart_button["default_surface"]
        )
        self.screen.blit(restart_bg, restart_rect.topleft)
        pygame.draw.rect(self.screen, WHITE, restart_rect, width=2, border_radius=6)

        restart_label = self.fonts["button"].render("Restart", True, WHITE)
        self.screen.blit(restart_label, restart_label.get_rect(center=restart_rect.center))

        hint_surface = self.fonts["hint"].render(
            "Press R / Enter or tap Restart", True, WHITE
        )
        hint_rect = hint_surface.get_rect(
            center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 150)
        )
        self.screen.blit(hint_surface, hint_rect)

    def render(self):
        self.screen.fill(BLACK)
        self.all_sprites.draw(self.screen)
        self._draw_hud()

        if self.game_over:
            self._draw_game_over_overlay()
        else:
            draw_buttons(self.screen, self.buttons, self.fonts["button"])

        pygame.display.flip()

    def run(self):
        while self.running:
            self.clock.tick(FPS)
            for event in pygame.event.get():
                self.handle_event(event)
            self.update()
            self.render()


def main():
    pygame.init()
    try:
        game = Game()
        game.run()
    finally:
        pygame.quit()


if __name__ == "__main__":
    main()
