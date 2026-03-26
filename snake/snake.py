"""Snake model and behavior."""

from __future__ import annotations

import random

from snake.direction import Direction


Position = tuple[int, int]


class Snake:
    def __init__(self, start: Position) -> None:
        self.body: list[Position] = [start, (start[0] - 1, start[1]), (start[0] - 2, start[1])]
        self.direction = Direction.RIGHT
        self.pending_growth = 0

    @property
    def head(self) -> Position:
        return self.body[0]

    def choose_random_direction(self, grid_width: int, grid_height: int) -> None:
        valid_directions: list[Direction] = []
        for direction in Direction:
            if direction == self.direction.opposite():
                continue
            next_pos = self._next_position(direction)
            if not self._is_inside(next_pos, grid_width, grid_height):
                continue
            if next_pos in self.body:
                continue
            valid_directions.append(direction)

        if valid_directions:
            self.direction = random.choice(valid_directions)

    def move(self) -> None:
        new_head = self._next_position(self.direction)
        self.body.insert(0, new_head)
        if self.pending_growth > 0:
            self.pending_growth -= 1
        else:
            self.body.pop()

    def grow(self, amount: int = 1) -> None:
        self.pending_growth += amount

    def hits_itself(self) -> bool:
        return self.head in self.body[1:]

    def _next_position(self, direction: Direction) -> Position:
        dx, dy = direction.vector
        return self.head[0] + dx, self.head[1] + dy

    @staticmethod
    def _is_inside(position: Position, grid_width: int, grid_height: int) -> bool:
        x, y = position
        return 0 <= x < grid_width and 0 <= y < grid_height
