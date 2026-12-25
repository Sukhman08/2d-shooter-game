# 2D Shooter Game

A small, classic top-down 2D shooter built with Python and Pygame. Dodge falling red blocks, shoot them down for points, and beat your session high score. It works on desktop with a keyboard and mouse, and also includes on-screen multi-touch controls for mobile screens.

## Features

- Smooth 8-way player movement with normalized diagonal speed.
- Shooting, falling enemies, collision detection, and accurate multi-enemy hit scoring.
- On-screen D-pad and shoot button with real multi-touch support so you can move and fire at the same time.
- Game Over screen with final score, session high score, and one-click or keyboard restart.
- Clean exit with `Esc` or closing the window.
- Shared configuration constants in `settings.py` so sizes, colors, and speeds live in one place.

## Controls

### Keyboard
- **Arrow Keys** — Move (up, down, left, right)
- **Space** — Shoot
- **R / Enter** — Restart after Game Over
- **Esc** — Quit

### Touch / Mouse
- **D-pad (bottom-left)** — Move in any direction
- **Circular button (bottom-right)** — Shoot
- **Restart button (Game Over screen)** — Start a new run

## Quick Start

Python 3.10+ is recommended.

> **Python 3.14+ note:** If `pygame` does not have a prebuilt wheel for your Python version yet, you can install [`pygame-ce`](https://pyga.me/) as a drop-in replacement (`uv pip install pygame-ce` or `pip install pygame-ce`).

### Using `uv`

```bash
uv venv
uv pip install -r requirements.txt
uv run python main.py
```

### Using `pip`

```bash
python -m venv .venv
# Windows (PowerShell): .venv\Scripts\Activate.ps1
# macOS / Linux:        source .venv/bin/activate
pip install -r requirements.txt
python main.py
```

### Termux (Android)

If you want to run this on Android with Termux, install the native SDL dependencies first:

```bash
pkg update && pkg upgrade
pkg install python clang libjpeg-turbo libwebp sdl2 sdl2-image sdl2-mixer sdl2-ttf sdl2-net
pip install -r requirements.txt
python main.py
```

Package names in Termux occasionally shift across releases, so if `pygame` fails to build, try `pygame-ce` or check the current Termux Pygame wiki/guides.

## Project Structure

- `main.py` — Game loop, event/multi-touch handling, HUD, and Game Over/Restart flow.
- `player.py` — `Player` and `Bullet` sprites.
- `enemy.py` — `Enemy` sprite.
- `settings.py` — Shared screen dimensions, colors, speeds, and button layout constants.
- `requirements.txt` — Python dependency (`pygame>=2.5.0`).

## Notes

- High scores are tracked for the current play session only (nothing is saved to disk yet).
- There are no sound effects, power-ups, or progressive difficulty waves yet — just the core arcade loop.

## License

This project is licensed under the [MIT License](LICENSE).
