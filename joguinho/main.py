import pygame
import random

# Inicialização
pygame.init()

# Configurações de Tela
LARGURA = 800
ALTURA = 600
TAMANHO_CELULA = 20
VELOCIDADE = 12

tela = pygame.display.set_mode((LARGURA, ALTURA))
pygame.display.set_caption("Snake Game Pro")
relogio = pygame.time.Clock()

# Cores (Paleta Neon/Dark)
COR_FUNDO = (18, 18, 24)
COR_GRADE = (28, 28, 38)
COR_COBRA_CABETA = (0, 255, 150)
COR_COBRA_CORPO = (0, 200, 120)
COR_COMIDA = (255, 60, 90)
COR_TEXTO = (240, 240, 240)
COR_GAME_OVER = (255, 80, 80)

# Fontes
fonte_placar = pygame.font.SysFont("Trebuchet MS", 24, bold=True)
fonte_game_over = pygame.font.SysFont("Trebuchet MS", 48, bold=True)
fonte_subtexto = pygame.font.SysFont("Trebuchet MS", 22)


def desenhar_grade():
    for x in range(0, LARGURA, TAMANHO_CELULA):
        pygame.draw.line(tela, COR_GRADE, (x, 0), (x, ALTURA))
    for y in range(0, ALTURA, TAMANHO_CELULA):
        pygame.draw.line(tela, COR_GRADE, (0, y), (LARGURA, y))


def desenhar_cobra(corpo_cobra):
    for i, bloco in enumerate(corpo_cobra):
        cor = COR_COBRA_CABETA if i == len(corpo_cobra) - 1 else COR_COBRA_CORPO
        rect = pygame.Rect(bloco[0], bloco[1], TAMANHO_CELULA, TAMANHO_CELULA)
        pygame.draw.rect(tela, cor, rect, border_radius=5)


def desenhar_comida(comida_x, comida_y):
    centro_x = int(comida_x + TAMANHO_CELULA / 2)
    centro_y = int(comida_y + TAMANHO_CELULA / 2)
    raio = int(TAMANHO_CELULA / 2)
    pygame.draw.circle(tela, COR_COMIDA, (centro_x, centro_y), raio)


def mostrar_placar(pontos):
    texto = fonte_placar.render(f"Pontos: {pontos}", True, COR_TEXTO)
    tela.blit(texto, [15, 12])


def gerar_comida():
    comida_x = round(random.randrange(0, LARGURA - TAMANHO_CELULA) / float(TAMANHO_CELULA)) * TAMANHO_CELULA
    comida_y = round(random.randrange(0, ALTURA - TAMANHO_CELULA) / float(TAMANHO_CELULA)) * TAMANHO_CELULA
    return comida_x, comida_y


def roda_jogo():
    fim_de_jogo = False
    game_over = False

    x1 = LARGURA / 2
    y1 = ALTURA / 2

    x1_mudanca = 0
    y1_mudanca = 0

    corpo_cobra = []
    comprimento_cobra = 1

    comida_x, comida_y = gerar_comida()

    while not fim_de_jogo:

        # Tela de Game Over
        while game_over:
            tela.fill(COR_FUNDO)
            desenhar_grade()

            msg_main = fonte_game_over.render("FIM DE JOGO!", True, COR_GAME_OVER)
            msg_pontos = fonte_placar.render(f"Pontuação Final: {comprimento_cobra - 1}", True, COR_TEXTO)
            msg_sub = fonte_subtexto.render("Pressione [C] para Jogar Novamente ou [Q] para Sair", True, COR_TEXTO)

            tela.blit(msg_main, [LARGURA / 2 - msg_main.get_width() / 2, ALTURA / 3])
            tela.blit(msg_pontos, [LARGURA / 2 - msg_pontos.get_width() / 2, ALTURA / 3 + 60])
            tela.blit(msg_sub, [LARGURA / 2 - msg_sub.get_width() / 2, ALTURA / 3 + 120])

            pygame.display.update()

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    fim_de_jogo = True
                    game_over = False
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_q:
                        fim_de_jogo = True
                        game_over = False
                    if event.key == pygame.K_c:
                        roda_jogo()
                        return

        # Captura de Eventos
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                fim_de_jogo = True
            if event.type == pygame.KEYDOWN:
                # Evita inversão de sentido instantânea
                if event.key == pygame.K_LEFT and x1_mudanca == 0:
                    x1_mudanca = -TAMANHO_CELULA
                    y1_mudanca = 0
                elif event.key == pygame.K_RIGHT and x1_mudanca == 0:
                    x1_mudanca = TAMANHO_CELULA
                    y1_mudanca = 0
                elif event.key == pygame.K_UP and y1_mudanca == 0:
                    y1_mudanca = -TAMANHO_CELULA
                    x1_mudanca = 0
                elif event.key == pygame.K_DOWN and y1_mudanca == 0:
                    y1_mudanca = TAMANHO_CELULA
                    x1_mudanca = 0

        # Colisão com as Paredes
        if x1 >= LARGURA or x1 < 0 or y1 >= ALTURA or y1 < 0:
            game_over = True

        x1 += x1_mudanca
        y1 += y1_mudanca

        tela.fill(COR_FUNDO)
        desenhar_grade()
        desenhar_comida(comida_x, comida_y)

        cabeca_cobra = [x1, y1]
        corpo_cobra.append(cabeca_cobra)

        if len(corpo_cobra) > comprimento_cobra:
            del corpo_cobra[0]

        # Colisão com o próprio corpo
        for bloco in corpo_cobra[:-1]:
            if bloco == cabeca_cobra and comprimento_cobra > 1:
                game_over = True

        desenhar_cobra(corpo_cobra)
        mostrar_placar(comprimento_cobra - 1)

        pygame.display.update()

        # Colisão com a Comida
        if x1 == comida_x and y1 == comida_y:
            comida_x, comida_y = gerar_comida()
            comprimento_cobra += 1

        relogio.tick(VELOCIDADE)

    pygame.quit()


roda_jogo()