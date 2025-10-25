import sys
import random
from dataclasses import dataclass
from typing import List, Tuple

import pygame

# Constants for game configuration
WINDOW_WIDTH = 640
WINDOW_HEIGHT = 480
GRID_SIZE = 20
GRID_WIDTH = WINDOW_WIDTH // GRID_SIZE
GRID_HEIGHT = WINDOW_HEIGHT // GRID_SIZE
SNAKE_SPEED = 10

# Colors
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
GREEN = (0, 255, 0)
RED = (255, 0, 0)


@dataclass
class Point:
    x: int
    y: int


class Snake:
    def __init__(self) -> None:
        self.positions: List[Point] = [Point(GRID_WIDTH // 2, GRID_HEIGHT // 2)]
        self.direction: Point = Point(1, 0)

    def move(self) -> None:
        head = self.get_head_position()
        new_head = Point((head.x + self.direction.x) % GRID_WIDTH,
                         (head.y + self.direction.y) % GRID_HEIGHT)
        if new_head in self.positions:
            raise ValueError("Snake collided with itself")
        self.positions.insert(0, new_head)

    def get_head_position(self) -> Point:
        return self.positions[0]

    def turn(self, direction: Point) -> None:
        # Prevent the snake from reversing directly
        if len(self.positions) > 1 and Point(-self.direction.x, -self.direction.y) == direction:
            return
        self.direction = direction

    def grow(self) -> None:
        # When growing, simply retain the new head without removing the tail
        pass

    def shrink(self) -> None:
        self.positions.pop()


class Food:
    def __init__(self, snake: Snake) -> None:
        self.position = self.random_position(snake)

    def random_position(self, snake: Snake) -> Point:
        while True:
            pos = Point(random.randint(0, GRID_WIDTH - 1), random.randint(0, GRID_HEIGHT - 1))
            if pos not in snake.positions:
                return pos

    def respawn(self, snake: Snake) -> None:
        self.position = self.random_position(snake)


def draw_object(surface: pygame.Surface, position: Point, color: Tuple[int, int, int]) -> None:
    rect = pygame.Rect(position.x * GRID_SIZE, position.y * GRID_SIZE, GRID_SIZE, GRID_SIZE)
    pygame.draw.rect(surface, color, rect)


def draw_grid(surface: pygame.Surface) -> None:
    for y in range(0, int(GRID_HEIGHT)):
        for x in range(0, int(GRID_WIDTH)):
            rect = pygame.Rect(x * GRID_SIZE, y * GRID_SIZE, GRID_SIZE, GRID_SIZE)
            pygame.draw.rect(surface, (40, 40, 40), rect, 1)


def game_over(screen: pygame.Surface, score: int) -> None:
    font = pygame.font.SysFont("arial", 36)
    message = font.render(f"Game Over! Score: {score}", True, WHITE)
    rect = message.get_rect(center=(WINDOW_WIDTH // 2, WINDOW_HEIGHT // 2))
    screen.blit(message, rect)
    pygame.display.flip()
    pygame.time.wait(3000)


def main() -> None:
    pygame.init()
    screen = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
    pygame.display.set_caption("Snake Game")
    clock = pygame.time.Clock()

    snake = Snake()
    food = Food(snake)
    score = 0

    running = True
    while running:
        clock.tick(SNAKE_SPEED)
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_UP:
                    snake.turn(Point(0, -1))
                elif event.key == pygame.K_DOWN:
                    snake.turn(Point(0, 1))
                elif event.key == pygame.K_LEFT:
                    snake.turn(Point(-1, 0))
                elif event.key == pygame.K_RIGHT:
                    snake.turn(Point(1, 0))

        try:
            snake.move()
        except ValueError:
            game_over(screen, score)
            break

        if snake.get_head_position() == food.position:
            snake.grow()
            food.respawn(snake)
            score += 1
        else:
            snake.shrink()

        screen.fill(BLACK)
        draw_grid(screen)
        for pos in snake.positions:
            draw_object(screen, pos, GREEN)
        draw_object(screen, food.position, RED)

        score_font = pygame.font.SysFont("arial", 24)
        score_surface = score_font.render(f"Score: {score}", True, WHITE)
        screen.blit(score_surface, (5, 5))

        pygame.display.update()

    pygame.quit()
    sys.exit()


if __name__ == "__main__":
    main()
