"""Módulo que implementa a cobrinha (estado e desenho)."""

import pygame
from .settings import SQUARE_SIZE, GREEN

class Snake:
    def __init__(self, start_x: int, start_y: int):
        self.head_x = start_x
        self.head_y = start_y
        # deslocamento atual (pixels por atualização)
        self.dx = 0
        self.dy = 0
        self.length = 1
        # corpo como lista de [x, y]
        self.body = []

    def set_direction_from_key(self, key):
        # mapeia tecla para deslocamento alinhado à grade
        if key == pygame.K_DOWN:
            self.dx, self.dy = 0, SQUARE_SIZE
        elif key == pygame.K_UP:
            self.dx, self.dy = 0, -SQUARE_SIZE
        elif key == pygame.K_RIGHT:
            self.dx, self.dy = SQUARE_SIZE, 0
        elif key == pygame.K_LEFT:
            self.dx, self.dy = -SQUARE_SIZE, 0

    def move(self):
        self.head_x += self.dx
        self.head_y += self.dy
        # armazena posição atual como inteiros alinhados à grade
        self.body.append([int(self.head_x), int(self.head_y)])
        if len(self.body) > self.length:
            del self.body[0]

    def grow(self):
        self.length += 1

    def check_self_collision(self):
        # verifica se a cabeça colidiu com qualquer parte do corpo
        for segment in self.body[:-1]:
            if segment == [self.head_x, self.head_y]:
                return True
        return False

    def draw(self, surface):
        for segment in self.body:
            pygame.draw.rect(surface, GREEN, [segment[0], segment[1], SQUARE_SIZE, SQUARE_SIZE])

