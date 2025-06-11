# Simple 2D Shooter Game

A basic top-down 2D shooter game built with Python and Pygame.

## Features (Current)

*   Player character (white triangle) controlled by arrow keys (up, down, left, right).
*   Shooting mechanism (Spacebar).
*   Enemies (red squares) that spawn periodically from the top and move downwards.
*   Collision detection:
    *   Player bullets destroy enemies.
    *   Enemies colliding with the player end the game.
*   Scoring system: Points awarded for destroying enemies.
*   Game Over state with score display.
*   On-screen touch controls for movement and shooting.

## Requirements

*   Python 3.x
*   Pygame

## Setup and Installation

1.  **Ensure Python is installed.**
    You can download it from [python.org](https://www.python.org/).

2.  **Install Pygame:**
    Open your terminal or command prompt and run:
    ```bash
    pip install pygame
    ```

    **For Termux users (Android):**
    Termux provides packages for Python and Pygame. You might need to install some dependencies first.
    ```bash
    pkg update && pkg upgrade
    pkg install python clang libjpeg-turbo libwebp sdl2 sdl2-image sdl2-mixer sdl2-ttf sdl2-net
    pip install pygame
    ```
    (Note: Specific dependencies for Termux can sometimes change. If you encounter issues, you may need to search for current Termux Pygame installation guides.)

## How to Run the Game

1.  Navigate to the game's directory in your terminal:
    ```bash
    cd path/to/your/game_directory
    ```
2.  Run the main game file:
    ```bash
    python main.py
    ```

## Controls

*   **Arrow Up:** Move player up
*   **Arrow Down:** Move player down
*   **Arrow Left:** Move player left
*   **Arrow Right:** Move player right
*   **Spacebar:** Shoot

### On-Screen Controls (Mobile/Touch):

These controls are designed for touch-enabled devices and supplement keyboard input.

*   **Movement:** Use the directional arrow buttons (Up, Down, Left, Right) typically found on the bottom-left of the screen.
*   **Shoot:** Use the circular shoot button typically found on the bottom-right of the screen.

## Future Enhancements (Planned from Original Request)

*   More enemy variations.
*   Weapon upgrades and player abilities.
*   Endless gameplay with increasing difficulty.
*   Proper character graphics.
*   Mobile-friendly controls (on-screen).
*   Sound effects and music.
