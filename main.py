# configurações iniciais

import pygame
import random

pygame.init()
pygame.display.set_caption("Snake Game - Python Básico")

# definições da tela do jogo
largura_tela, altura_tela = 700, 500
tela = pygame.display.set_mode((largura_tela, altura_tela))
relogio = pygame.time.Clock()

# cores em RGB
preto = (0, 0, 0)
branco = (255, 255, 255)
vermelho = (255, 0, 0)
verde = (0, 255, 0)

# parâmetros do jogo
tamanho_quadrado = 20
velocidade_atualizacao_jogo = 10

def gerar_posicao_comida():
    # Gera posições alinhadas à grade (múltiplos de tamanho_quadrado)
    # Usamos randrange com step para garantir que a comida caia exatamente em uma célula da grade
    comida_x = random.randrange(0, largura_tela, tamanho_quadrado)
    comida_y = random.randrange(0, altura_tela, tamanho_quadrado)

    return comida_x, comida_y

def desenhar_comida(tamanho, comida_x, comida_y):
    pygame.draw.rect(tela, vermelho, [comida_x, comida_y, tamanho, tamanho])

def desenhar_cobrinha(tamanho_pixel, pixels_cobrinha):
    for pixel in pixels_cobrinha:
        pygame.draw.rect(tela, verde, [pixel[0], pixel[1], tamanho_pixel, tamanho_pixel])

def definir_pontuacao(pontuacao):
    fonte = pygame.font.SysFont("Helvetica", 20)
    texto = fonte.render(f"Pontos: {pontuacao}", True, branco)
    tela.blit(texto, [1, 1])

def definir_deslocamento_cobrinha(tecla):
    # valores padrão (se tecla não for uma das setas, não muda o deslocamento)
    deslocamento_x = 0
    deslocamento_y = 0

    if tecla == pygame.K_DOWN:
        deslocamento_x = 0
        deslocamento_y = tamanho_quadrado
    elif tecla == pygame.K_UP:
        deslocamento_x = 0
        deslocamento_y = - tamanho_quadrado
    elif tecla == pygame.K_RIGHT:
        deslocamento_x = tamanho_quadrado
        deslocamento_y = 0
    elif tecla == pygame.K_LEFT:
        deslocamento_x = - tamanho_quadrado
        deslocamento_y = 0

    return deslocamento_x, deslocamento_y

def rodar_jogo():
    fim_jogo = False

    # posição inicial da cobrinha
    # Alinha a posição inicial ao grid para que a cobrinha e a comida compartilhem a mesma grade
    cobrinha_x = ((largura_tela // 2) // tamanho_quadrado) * tamanho_quadrado
    cobrinha_y = ((altura_tela // 2) // tamanho_quadrado) * tamanho_quadrado

    # deslocamento inicial da cobrinha
    deslocamento_x = 0
    deslocamento_y = 0

    # tamanho inicial da cobrinha
    tamanho_cobrinha = 1
    pixels_cobrinha = []

    # posição inicial da comida
    comida_x, comida_y = gerar_posicao_comida()

    # garante que a comida não apareça sobre a cobrinha inicial
    while [comida_x, comida_y] in pixels_cobrinha:
        comida_x, comida_y = gerar_posicao_comida()

    while not fim_jogo:
        tela.fill(preto)

        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                fim_jogo = True
            # Se o usuário apertou uma tecla
            elif evento.type == pygame.KEYDOWN:
                deslocamento_x, deslocamento_y = definir_deslocamento_cobrinha(evento.key)

        # desenhar comida
        desenhar_comida(tamanho_quadrado, comida_x, comida_y)

        # atualizar deslocamento cobrinha

        # se a cobrinha bateu na borda da tela
        if cobrinha_x < 0 or cobrinha_x >= largura_tela or cobrinha_y < 0 or cobrinha_y >= altura_tela:
            fim_jogo = True

        cobrinha_x += deslocamento_x
        cobrinha_y += deslocamento_y

        # desenhar cobrinha
        # armazena posições como inteiros alinhados à grade
        pixels_cobrinha.append([int(cobrinha_x), int(cobrinha_y)])

        if len(pixels_cobrinha) > tamanho_cobrinha:
            del pixels_cobrinha[0]

        # se a cobrinha baeteu no próprio corpo
        for pixel in pixels_cobrinha[:-1]:
            if pixel == [cobrinha_x, cobrinha_y]:
                fim_jogo = True

        desenhar_cobrinha(tamanho_quadrado, pixels_cobrinha)

        # definir da pontuação do jogo
        definir_pontuacao(tamanho_cobrinha - 1)

        # atualizar tela
        pygame.display.update()

        # criar da nova comida
        if cobrinha_x == comida_x and cobrinha_y == comida_y:
            tamanho_cobrinha += 1
            comida_x, comida_y = gerar_posicao_comida()

        relogio.tick(velocidade_atualizacao_jogo)

rodar_jogo()