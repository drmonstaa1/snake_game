"""Food model for snake game."""

from __future__ import annotations

import random


Position = tuple[int, int]


class Food:
    def __init__(self, grid_width: int, grid_height: int) -> None:
        self.grid_width = grid_width
        self.grid_height = grid_height
        self.position: Position = (0, 0)

    def respawn(self, blocked_positions: set[Position]) -> None:
        available: list[Position] = [
            (x, y)
            for x in range(self.grid_width)
            for y in range(self.grid_height)
            if (x, y) not in blocked_positions
        ]
        if not available:
            return
        self.position = random.choice(available)
