"""Loop principal do jogo e integração dos módulos."""

import pygame
from .settings import WIDTH, HEIGHT, SQUARE_SIZE, FPS, BLACK, WHITE, CAPTION
from .snake import Snake
from .food import Food


class Game:
    def __init__(self):
        pygame.init()
        pygame.display.set_caption(CAPTION)
        self.screen = pygame.display.set_mode((WIDTH, HEIGHT))
        self.clock = pygame.time.Clock()

        # posição inicial alinhada à grade
        start_x = ((WIDTH // 2) // SQUARE_SIZE) * SQUARE_SIZE
        start_y = ((HEIGHT // 2) // SQUARE_SIZE) * SQUARE_SIZE

        self.snake = Snake(start_x, start_y)
        self.food = Food()
        # garante que a comida não nasça sobre a cobrinha
        self.food.spawn(avoid_positions=self.snake.body)

        self.running = True

    def _get_start_pos(self):
        start_x = ((WIDTH // 2) // SQUARE_SIZE) * SQUARE_SIZE
        start_y = ((HEIGHT // 2) // SQUARE_SIZE) * SQUARE_SIZE
        return start_x, start_y

    def reset(self):
        """Reinicia o estado do jogo (para reiniciar após Game Over)."""
        start_x, start_y = self._get_start_pos()
        self.snake = Snake(start_x, start_y)
        self.food = Food()
        self.food.spawn(avoid_positions=self.snake.body)
        self.running = True

    def game_over_screen(self):
        """Mostra a tela de Game Over e aguarda R para reiniciar ou Q/ESC para sair.

        Retorna True se o jogador escolher reiniciar, False para sair.
        """
        fonte_grande = pygame.font.SysFont("Helvetica", 48)
        fonte_pequena = pygame.font.SysFont("Helvetica", 20)

        while True:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    return False
                elif event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_r:
                        return True
                    if event.key == pygame.K_q or event.key == pygame.K_ESCAPE:
                        return False

            # desenha fundo e textos
            self.screen.fill(BLACK)
            titulo = fonte_grande.render("GAME OVER", True, WHITE)
            pontos = fonte_pequena.render(f"Pontos: {self.snake.length - 1}", True, WHITE)
            instrucoes = fonte_pequena.render("Pressione R para reiniciar ou Q/ESC para sair", True, WHITE)

            # centraliza os textos
            titulo_rect = titulo.get_rect(center=(WIDTH // 2, HEIGHT // 2 - 40))
            pontos_rect = pontos.get_rect(center=(WIDTH // 2, HEIGHT // 2 + 10))
            instr_rect = instrucoes.get_rect(center=(WIDTH // 2, HEIGHT // 2 + 40))

            self.screen.blit(titulo, titulo_rect)
            self.screen.blit(pontos, pontos_rect)
            self.screen.blit(instrucoes, instr_rect)

            pygame.display.update()
            # reduz uso de CPU
            self.clock.tick(10)

    def handle_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
            elif event.type == pygame.KEYDOWN:
                self.snake.set_direction_from_key(event.key)

    def update(self):
        # checar colisão com borda antes de mover para manter comportamento similar ao original
        next_x = self.snake.head_x + self.snake.dx
        next_y = self.snake.head_y + self.snake.dy

        if next_x < 0 or next_x >= WIDTH or next_y < 0 or next_y >= HEIGHT:
            self.running = False
            return

        self.snake.move()

        if self.snake.check_self_collision():
            self.running = False
            return

        # pegar comida
        if self.snake.head_x == self.food.x and self.snake.head_y == self.food.y:
            self.snake.grow()
            # passa posições da cobrinha para evitar spawn sobre o corpo
            self.food.spawn(avoid_positions=self.snake.body)

    def draw(self):
        self.screen.fill(BLACK)
        # desenha comida e cobrinha
        self.food.draw(self.screen)
        self.snake.draw(self.screen)

        # desenhar pontuação
        fonte = pygame.font.SysFont("Helvetica", 20)
        texto = fonte.render(f"Pontos: {self.snake.length - 1}", True, WHITE)
        self.screen.blit(texto, [1, 1])

        pygame.display.update()

    def run(self):
        # loop principal que permite reiniciar após Game Over
        while True:
            # loop do jogo em si
            while self.running:
                self.handle_events()
                self.update()
                self.draw()
                self.clock.tick(FPS)

            # Ao sair do loop, apresentamos Game Over
            restart = self.game_over_screen()
            if restart:
                self.reset()
                continue
            else:
                break

