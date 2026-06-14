import pygame
import sys
import random
import json
import os

# Define some constants
WIDTH = 800
HEIGHT = 600
SNAKE_SIZE = 20
FPS = 10
HIGH_SCORE_FILE = 'high_score.json'

# Set up some colors
YELLOW = (255, 255, 0)
BLACK = (0, 0, 0)
GREEN = (0, 255, 0)
RED = (255, 0, 0)

# Initialize the game
pygame.init()
gameDisplay = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption('Snake Game')
clock = pygame.time.Clock()
font = pygame.font.SysFont(None, 35)


class SnakeGame:
    def __init__(self):
        self.score = 0
        self.high_score = self._load_high_score()
        self.done = False

    def _load_high_score(self):
        if os.path.exists(HIGH_SCORE_FILE):
            try:
                with open(HIGH_SCORE_FILE, 'r') as f:
                    data = json.load(f)
                    return data.get('high_score', 0)
            except:
                return 0
        return 0

    def _save_high_score(self):
        if self.score > self.high_score:
            self.high_score = self.score
            try:
                with open(HIGH_SCORE_FILE, 'w') as f:
                    json.dump({'high_score': self.high_score}, f)
            except:
                pass

    def play(self):
        try:
            snake_pos = [100, 100]
            snake_body = [[100, 100], [80, 100], [60, 100]]
            direction = 'RIGHT'
            change_to = direction

            food_pos = self._spawn_food(snake_body)
            food_spawned = True

            while not self.done:
                for event in pygame.event.get():
                    if event.type == pygame.QUIT:
                        pygame.quit()
                        sys.exit()
                    elif event.type == pygame.KEYDOWN:
                        if event.key == pygame.K_LEFT and direction != 'RIGHT':
                            change_to = 'LEFT'
                        elif event.key == pygame.K_RIGHT and direction != 'LEFT':
                            change_to = 'RIGHT'
                        elif event.key == pygame.K_UP and direction != 'DOWN':
                            change_to = 'UP'
                        elif event.key == pygame.K_DOWN and direction != 'UP':
                            change_to = 'DOWN'

                direction = change_to

                if direction == 'LEFT':
                    snake_pos[0] -= SNAKE_SIZE
                elif direction == 'RIGHT':
                    snake_pos[0] += SNAKE_SIZE
                elif direction == 'UP':
                    snake_pos[1] -= SNAKE_SIZE
                elif direction == 'DOWN':
                    snake_pos[1] += SNAKE_SIZE

                snake_body.insert(0, list(snake_pos))

                if snake_pos[0] == food_pos[0] and snake_pos[1] == food_pos[1]:
                    self.score += 10
                    food_spawned = False
                else:
                    snake_body.pop()

                if not food_spawned:
                    food_pos = self._spawn_food(snake_body)
                    food_spawned = True

                if (snake_pos[0] < 0 or snake_pos[0] >= WIDTH or
                        snake_pos[1] < 0 or snake_pos[1] >= HEIGHT):
                    self.done = True

                if snake_pos in snake_body[1:]:
                    self.done = True

                gameDisplay.fill(BLACK)
                for pos in snake_body:
                    pygame.draw.rect(gameDisplay, YELLOW, pygame.Rect(pos[0], pos[1], SNAKE_SIZE, SNAKE_SIZE))
                pygame.draw.rect(gameDisplay, GREEN, pygame.Rect(food_pos[0], food_pos[1], SNAKE_SIZE, SNAKE_SIZE))

                score_text = font.render(f'Score: {self.score}', True, RED)
                gameDisplay.blit(score_text, (10, 10))

                high_score_text = font.render(f'High Score: {self.high_score}', True, RED)
                gameDisplay.blit(high_score_text, (10, 40))

                if self.done:
                    self._save_high_score()
                    game_over_text = font.render(f'Game Over! Score: {self.score}', True, RED)
                    gameDisplay.blit(game_over_text, (WIDTH // 2 - 100, HEIGHT // 2))
                    pygame.display.update()
                    pygame.time.wait(2000)

                pygame.display.update()
                clock.tick(FPS)
        except Exception as e:
            print("An error occurred:", str(e))

    def _spawn_food(self, snake_body):
        while True:
            x = random.randrange(0, WIDTH // SNAKE_SIZE) * SNAKE_SIZE
            y = random.randrange(0, HEIGHT // SNAKE_SIZE) * SNAKE_SIZE
            if [x, y] not in snake_body:
                return [x, y]


if __name__ == "__main__":
    game = SnakeGame()
    game.play()