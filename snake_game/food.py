"""Módulo para gerenciar a comida (posição e desenho)."""

import random
from .settings import WIDTH, HEIGHT, SQUARE_SIZE, RED


class Food:
    def __init__(self):
        self.x = 0
        self.y = 0

    def spawn(self, avoid_positions=None):
        """Gera uma posição alinhada à grade e que não esteja em avoid_positions."""
        if avoid_positions is None:
            avoid_positions = []

        while True:
            x = random.randrange(0, WIDTH, SQUARE_SIZE)
            y = random.randrange(0, HEIGHT, SQUARE_SIZE)
            if [x, y] not in avoid_positions:
                self.x, self.y = x, y
                return

    def draw(self, surface):
        import pygame

        pygame.draw.rect(surface, RED, [self.x, self.y, SQUARE_SIZE, SQUARE_SIZE])

