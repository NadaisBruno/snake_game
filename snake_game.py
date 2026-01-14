import pygame
import random

# inicializar o jogo
pygame.init()
# Definimos o tamanho da janela
largura = 800
altura = 600
screen = pygame.display.set_mode((largura, altura))
pygame.display.set_caption("Snake Game")
relogio = pygame.time.Clock()

# tamanho da cobra
tamanho_bloco = 10
# coordenadas da cabeca, tronco e cauda da cobra
cobra = [(100, 100), (80, 100), (60, 100)]
direcao_da_cobra = (1, 0)  # a cobra move-se para a direita
nova_direcao = (1, 0)
pontuacao = 0

# velocidade inicial da cobra
velocidade = 8
# limite de velocidade minimo
velocidade_minima = 2

# fonte para o texto que vai aparecer na pontuacao
fonte_pontuacao = pygame.font.SysFont("comic sans ms", 25, bold=True)
# fonte para o texto GAME OVER
fonte_game_over = pygame.font.SysFont("comic sans ms", 40, bold=True)
game_over = False
# fonte para o texto GAME PAUSED
fonte_pause_game = pygame.font.SysFont("comic sans ms", 40, bold=True)
pause_game = False

# Aqui escolhemos uma posição ALEATÓRIA para a comida, mas NÃO em pixels soltos.
# Primeiro escolhemos um número de BLOCO (0 até ao último bloco que cabe no ecrã).
# Depois multiplicamos pelo tamanho do bloco para converter esse bloco em PIXELS.
# Isto garante que a comida fica alinhada com a grelha da cobra
# e que a cobra consegue apanhar a comida exatamente.
posicao_comida_x = random.randint(0, (largura // tamanho_bloco) - 1) * tamanho_bloco
posicao_comida_y = random.randint(0, (altura // tamanho_bloco) - 1) * tamanho_bloco
contador = 0
running = True
while running:
    # percorre todos os eventos, como por exemplo, ler eventos, teclado, rato, fechar janela // este for nao serve para desenhar nada
    for event in pygame.event.get():
        if event.type == pygame.QUIT:  # se o utilizador clicar no botao de fechar a janela...
            running = False  # … o jogo fecha

        # aqui detetamos o evento da tecla que e pressionada
        if event.type == pygame.KEYDOWN:
            # aqui detetamos o evento da tecla para faz a cobra subir
            if event.key == pygame.K_UP:
                nova_direcao = (0, -1)
            elif event.key == pygame.K_DOWN:
                nova_direcao = (0, 1)
            elif event.key == pygame.K_RIGHT:
                nova_direcao = (1, 0)
            elif event.key == pygame.K_LEFT:
                nova_direcao = (-1, 0)

            else:
                nova_direcao = direcao_da_cobra

            # aqui impedimos de a cobra ir para tras
            if nova_direcao != (-direcao_da_cobra[0], -direcao_da_cobra[1]):
                # se for valida,actualizamos a direcao da cobra
                direcao_da_cobra = nova_direcao

    # contador serve para controlar a velocidade da cobra
    # o loop corre 60 vezes por segundo mas nao queremos mover a cobra a cada frame porque senao ficava extremamente rapida
    contador += 1
    # quando o contador atingir 10 frames significa que passou tempo suficiente para a cobra dar um passo
    # quanto mais baixo e este valor mais, rapido ela anda
    if contador >= velocidade:
        # posicao actual da cabeca da cobra que esta no indice zero
        x_actual, y_actual = cobra[0]
        # actualizamos a posicao da cobra no eixo do x(indice 0) e no eixo do y(indice 1)
        novo_x = x_actual + direcao_da_cobra[0] * tamanho_bloco
        novo_y = y_actual + direcao_da_cobra[1] * tamanho_bloco
        # aqui verificamos se a cobra bate nas paredes do ecra e faz game over
        # usamos OR porque várias condicoes levam a mesma ação, o resultado é sempre o mesmo, ou seja, game over
        # elif faria mais sentido quando as condições levam a ações diferentes o que nao e o caso
        if (novo_x >= largura or
                novo_x < 0 or
                novo_y >= altura or
                novo_y < 0):
            print("bateu")
            # running = False
            game_over = True

        #
        nova_cabeca = (novo_x, novo_y)
        # Movimento da cobra: adicionamos uma nova cabeca a frente e removemos a cauda
        # inserimos no início da lista cobra a nova posicao da cobra no eixo do x e y, com a variavel nova_cabeca
        cobra.insert(0, nova_cabeca)

        # se a cobra comeu nao removemos a cauda para ela crescer
        if cobra[0] == (posicao_comida_x, posicao_comida_y):
            posicao_comida_x = random.randint(0, (largura // tamanho_bloco) - 1) * tamanho_bloco
            posicao_comida_y = random.randint(0, (altura // tamanho_bloco) - 1) * tamanho_bloco
            # aqui inserimos a lógica do incremento da pontuacao logo a seguir a cobra comer
            pontuacao += 1
            # aqui a cobra ao comer aumenta de velocidade
            if velocidade > velocidade_minima:
                velocidade -= 1
                print(velocidade)
                print("comeu")
        else:
            # se nao comeu removemos a cauda para ela manter o tamanho
            cobra.pop()

        # após mover a cobra voltamos a contador a zero para recomecar a contagem
        contador = 0

    # preenchemos a cor da janela
    screen.fill((50, 50, 50))

    if game_over:
        texto_gameover = fonte_game_over.render("Game Over", True, (255, 0, 0))
        texto_gameover_rect = texto_gameover.get_rect(center=(largura // 2, altura // 2))
        screen.blit(texto_gameover, texto_gameover_rect)


    for segmento in cobra:
        pygame.draw.rect(screen, (0, 255, 0), (segmento[0], segmento[1], tamanho_bloco, tamanho_bloco))

    # desenhamos a comida como um quadrado vermelho do mesmo tamanho dos blocos da cobra
    pygame.draw.rect(screen, (255, 0, 0), (posicao_comida_x, posicao_comida_y, tamanho_bloco, tamanho_bloco))

    # preparar a informacao da pontuacao para ser apresentado na janela
    # convertemos a pontuacao(numero) em texto para poder mostrar no ecra
    texto_pontuacao = fonte_pontuacao.render("Pontuação: " + str(pontuacao), True, (0, 0, 255))
    # desenhamos a pontuacao no ecra com blit
    screen.blit(texto_pontuacao, (10, 10))

    # atualizamos o ecra // podia usar o display.update() tambem
    pygame.display.flip()
    # frames por segundo
    relogio.tick(60)

pygame.quit()  # encerramos o programa corretamente
