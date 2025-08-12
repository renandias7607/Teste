import pygame
import random

pygame.init()  # iniciar o pygame para poder usar as coisas dele

pygame.display.set_caption("Insetos")  # titulo do jogo

largura, altura = 1500, 1000

# definindo o tamanho da tela
tela = pygame.display.set_mode((largura, altura))

tela_de_fundo = pygame.image.load("forest.png")

# cores RGB
preto = (0, 0, 0)
verde = (0, 255, 0)
branco = (255, 255, 255)
vermelho = (200, 30, 30)
azul = (0, 0, 255)
marrom = (150, 75, 10)
amarelo = (255, 255, 0)

relogio = pygame.time.Clock()  # definir um clock para rodar o jogo
# a cada clock o jogo carrega

# parametros do macaco

tamanho_macaco = 70

velocidade_jogo = 30

macaco_x = largura / 2
macaco_y = altura / 2

# parametros do inseto

tamanho_inseto = 50

# parametros da fruta
tamanho_fruta = 30


def gerar_inseto():  # funcao para gerar a posicao do inimigo
    inseto_y = 0
    inseto_x = 0
    # .randrange gera dentro de um intervalo
    # round arredondar
    valor = round(random.randrange(1, 4))
    if valor == 1:
        inseto_x = 250
    elif valor == 2:
        inseto_x = 750
    elif valor == 3:
        inseto_x = 1000
    # print(valor)
    return inseto_x, inseto_y


def gerar_grub():  # funcao para gerar a posicao do inimigo
    grub_x = 0
    # .randrange gera dentro de um intervalo
    # round arredondar
    valor = round(random.randrange(1, 4))
    if valor == 1:
        grub_x = 250
    elif valor == 2:
        grub_x = 750
    elif valor == 3:
        grub_x = 1250
    print(valor)
    return grub_x


def gerar_fruta():
    valor_x = round(random.randrange(1, 4))
    valor_y = round(random.randrange(1, 4))
    if valor_x == 1:
        fruta_x = 250
    elif valor_x == 2:
        fruta_x = 750
    elif valor_x == 3:
        fruta_x = 1250

    if valor_y == 1:
        fruta_y = 100
    elif valor_y == 2:
        fruta_y = 500
    elif valor_y == 3:
        fruta_y = 800

    return fruta_x, fruta_y


def desenhar_macaco(macaco_x, macaco_y, tamanho):  # funcao para desenhar o macaco
    pygame.draw.rect(tela, marrom, [macaco_x, macaco_y, tamanho, tamanho])


def desenhar_cipos(x):
    pygame.draw.rect(tela, branco, [x, 0, 6, 1000])


def mover_macaco(tecla):  # movimentar o macaco na tela
    # se a tecla for 'S' move para baixo
    if tecla == pygame.K_DOWN:
        macaco_x = 0
        macaco_y = 100

    if tecla == pygame.K_UP:
        macaco_x = 0
        macaco_y = -100

    if tecla == pygame.K_RIGHT:
        macaco_x = 500
        macaco_y = 0

    if tecla == pygame.K_LEFT:
        macaco_x = -500
        macaco_y = 0

    return macaco_x, macaco_y


def desenhar_inseto(tamanho, inseto_x, inseto_y):  # funcao para criar um inimigo na tela
    # rect retangulo
    pygame.draw.rect(tela, vermelho, [inseto_x, inseto_y, tamanho, tamanho])


def desenhar_grub(tamanho, grub_x, grub_y):  # funcao para criar um inimigo na tela
    # rect retangulo
    pygame.draw.rect(tela, verde, [grub_x, grub_y, tamanho, tamanho])


def desenhar_fruta(tamanho, fruta_x, fruta_y):  # funcao para criar fruta
    pygame.draw.rect(tela, amarelo, [fruta_x, fruta_y, tamanho, tamanho])


def desenhar_pontuacao(pontuacao):  # funcao para mostrar a pontuacao
    # cria uma fonte do tipo e tamanho
    fonte = pygame.font.SysFont("Helvetica", 50)

    # texto que aparece na tela,pixelado e cor
    texto = fonte.render(f"pontuação:{pontuacao}", True, azul)

    # desenha um texto na tela , posicao do texto
    tela.blit(texto, [5, 5])


def rodar_jogo():
    fim_do_jogo = False

    velocidade_x = 0.0
    velocidade_y = 0.0

    # define a posicao inicial do macaco
    atual_x = largura/2
    atual_y = altura/2

    inseto_x, inseto_y = gerar_inseto()  # gera a posicao do inseto

    grub_y = -500
    grub_x = gerar_grub()

    fruta_x, fruta_y = gerar_fruta()

    pontos = 0

    while not fim_do_jogo:
        # tela.fill(preto)
        tela.blit(tela_de_fundo, (0, 0))

        for evento in pygame.event.get():  # event.get retorna as açoes do usuario
            if evento.type == pygame.QUIT:
                fim_do_jogo = True
            elif evento.type == pygame.KEYDOWN:  # keydown = apertar tecla
                velocidade_x, velocidade_y = mover_macaco(evento.key)
                # se eu apertar uma tecla o macaco move
                atual_x += velocidade_x
                atual_y += velocidade_y

        # denhando os tres cipos
        desenhar_cipos(250)
        desenhar_cipos(750)
        desenhar_cipos(1250)

        # desenhar inimigos na tela
        if inseto_y < 1000:
            desenhar_inseto(tamanho_inseto, inseto_x, inseto_y)
            inseto_y += 10
        else:
            inseto_x, inseto_y = gerar_inseto()
        if grub_y < 1000:
            desenhar_grub(tamanho_inseto, grub_x, grub_y)
            grub_y += 10
        else:
            grub_y = 0
            grub_x = gerar_grub()

        desenhar_fruta(tamanho_fruta, fruta_x, fruta_y)

        # se o macaco e o inseto estiverem no mesmo lugar o jogo acaba
        if atual_x == grub_x and atual_y == grub_y:
            fim_do_jogo = True
        if atual_x == inseto_x and atual_y == inseto_y:
            fim_do_jogo = True
        # desenhar macaco
        desenhar_macaco(atual_x, atual_y, tamanho_macaco)

        # pontuacao
        desenhar_pontuacao(pontos)
        if atual_x == fruta_x and atual_y == fruta_y:
            pontos = pontos+1
            fruta_x, fruta_y = gerar_fruta()

        # atualizar a tela
        pygame.display.update()
        relogio.tick(velocidade_jogo)


rodar_jogo()
