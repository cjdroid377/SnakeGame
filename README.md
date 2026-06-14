# Snake Game

A classic Snake game built with Python and Pygame.

## Features

- Smooth snake movement with arrow key controls
- Food collection and snake growth
- Score tracking with persistent high score
- Collision detection (walls and self)
- Game over screen with final score

## Requirements

- Python 3.x
- Pygame

## Installation

```bash
pip install pygame
```

## How to Play

```bash
python SnakeGame.py
```

### Controls

| Key | Action |
|-----|--------|
| `←` | Move Left |
| `→` | Move Right |
| `↑` | Move Up |
| `↓` | Move Down |
| `Close Window` | Quit Game |

## Gameplay

1. Control the snake to eat the green food blocks
2. Each food eaten increases your score by 10 points
3. The snake grows longer with each food eaten
4. Avoid hitting walls or the snake's own body
5. Game ends on collision - high score is saved automatically

## High Score

High scores are persisted in `high_score.json` and displayed during gameplay.

## File Structure

```
.
├── SnakeGame.py      # Main game file
├── high_score.json   # Persistent high score storage (auto-generated)
└── README.md         # This file
```

## License

MIT License - feel free to use and modify.