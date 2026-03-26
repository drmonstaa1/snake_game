"""Game loop and rendering logic."""

from __future__ import annotations

import pygame

from snake.config import (
    BACKGROUND_COLOR,
    CELL_SIZE,
    FOOD_COLOR,
    FPS,
    GRID_COLOR,
    GRID_HEIGHT,
    GRID_WIDTH,
    SNAKE_BODY_COLOR,
    SNAKE_HEAD_COLOR,
    TEXT_COLOR,
    WINDOW_HEIGHT,
    WINDOW_WIDTH,
)
from snake.food import Food
from snake.snake import Snake


class Game:
    def __init__(self) -> None:
        pygame.init()
        self.screen = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
        pygame.display.set_caption("Random Snake - OOP")
        self.clock = pygame.time.Clock()
        self.font = pygame.font.SysFont("consolas", 22)
        self.running = True

        center = (GRID_WIDTH // 2, GRID_HEIGHT // 2)
        self.snake = Snake(start=center)
        self.food = Food(GRID_WIDTH, GRID_HEIGHT)
        self.food.respawn(set(self.snake.body))
        self.score = 0
        self.game_over = False

    def run(self) -> None:
        while self.running:
            self._handle_events()
            if not self.game_over:
                self._update()
            self._draw()
            self.clock.tick(FPS)
        pygame.quit()

    def _handle_events(self) -> None:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
            if event.type == pygame.KEYDOWN and event.key == pygame.K_r and self.game_over:
                self.__init__()

    def _update(self) -> None:
        self.snake.choose_random_direction(GRID_WIDTH, GRID_HEIGHT)
        self.snake.move()

        if self._hits_wall() or self.snake.hits_itself():
            self.game_over = True
            return

        if self.snake.head == self.food.position:
            self.snake.grow(2)
            self.score += 1
            self.food.respawn(set(self.snake.body))

    def _hits_wall(self) -> bool:
        x, y = self.snake.head
        return not (0 <= x < GRID_WIDTH and 0 <= y < GRID_HEIGHT)

    def _draw(self) -> None:
        self.screen.fill(BACKGROUND_COLOR)
        self._draw_grid()
        self._draw_food()
        self._draw_snake()
        self._draw_hud()
        pygame.display.flip()

    def _draw_grid(self) -> None:
        for x in range(0, WINDOW_WIDTH, CELL_SIZE):
            pygame.draw.line(self.screen, GRID_COLOR, (x, 0), (x, WINDOW_HEIGHT))
        for y in range(0, WINDOW_HEIGHT, CELL_SIZE):
            pygame.draw.line(self.screen, GRID_COLOR, (0, y), (WINDOW_WIDTH, y))

    def _draw_food(self) -> None:
        fx, fy = self.food.position
        rect = pygame.Rect(fx * CELL_SIZE, fy * CELL_SIZE, CELL_SIZE, CELL_SIZE)
        pygame.draw.rect(self.screen, FOOD_COLOR, rect, border_radius=4)

    def _draw_snake(self) -> None:
        for idx, (x, y) in enumerate(self.snake.body):
            color = SNAKE_HEAD_COLOR if idx == 0 else SNAKE_BODY_COLOR
            rect = pygame.Rect(x * CELL_SIZE, y * CELL_SIZE, CELL_SIZE, CELL_SIZE)
            pygame.draw.rect(self.screen, color, rect, border_radius=4)

    def _draw_hud(self) -> None:
        text = self.font.render(f"Score: {self.score}", True, TEXT_COLOR)
        self.screen.blit(text, (8, 8))

        if self.game_over:
            message = self.font.render("Game Over - R: restart", True, TEXT_COLOR)
            rect = message.get_rect(center=(WINDOW_WIDTH // 2, WINDOW_HEIGHT // 2))
            self.screen.blit(message, rect)
