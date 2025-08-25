import pygame
import random

# --- Configurações Iniciais ---
pygame.init()

# Define as dimensões da tela do jogo
largura, altura = 600, 400
tamanho_bloco = 20

# Define as cores em formato RGB
preto = (0, 0, 0)
branco = (255, 255, 255)
verde = (0, 255, 0)
vermelho = (255, 0, 0)

# Configura a tela e o título da janela
tela = pygame.display.set_mode((largura, altura))
pygame.display.set_caption("Jogo da Cobrinha")

# Relógio para controlar a velocidade do jogo
relogio = pygame.time.Clock()
velocidade_jogo = 10

# Fonte para o texto (pontuação, mensagens)
fonte_pontuacao = pygame.font.SysFont(None, 35)

# --- Funções do Jogo ---

def desenhar_cobra(lista_cobra):
    """Desenha cada bloco da cobra na tela."""
    for bloco in lista_cobra:
        pygame.draw.rect(tela, verde, [bloco[0], bloco[1], tamanho_bloco, tamanho_bloco])

def desenhar_comida(pos_comida):
    """Desenha a comida na tela."""
    pygame.draw.rect(tela, vermelho, [pos_comida[0], pos_comida[1], tamanho_bloco, tamanho_bloco])

def mostrar_pontuacao(pontuacao):
    """Mostra a pontuação na tela."""
    texto = fonte_pontuacao.render("Pontos: " + str(pontuacao), True, branco)
    tela.blit(texto, [0, 0])

def mensagem():
    """
    Exibe uma mensagem de "Game Over" em duas linhas, centralizada na tela.
    """
    fonte_msg = pygame.font.SysFont(None, 50)
    
    # Renderiza a primeira parte da mensagem
    texto_parte1 = fonte_msg.render("Você Perdeu! Pressione C", True, vermelho)
    # Renderiza a segunda parte da mensagem
    texto_parte2 = fonte_msg.render("para jogar de novo ou Q para sair", True, vermelho)
    
    # Obtém o retângulo do texto para centralizá-lo
    texto1_rect = texto_parte1.get_rect(center=(largura / 2, altura / 3))
    texto2_rect = texto_parte2.get_rect(center=(largura / 2, altura / 3 + 50))

    # Desenha os textos na tela
    tela.blit(texto_parte1, texto1_rect)
    tela.blit(texto_parte2, texto2_rect)

# --- Loop Principal do Jogo ---
def loop_jogo():
    fim_jogo = False
    perdeu_jogo = False

    # Posição inicial da cobra no centro da tela
    pos_x = largura / 2
    pos_y = altura / 2
    
    # Movimento inicial (a cobra não se move no início)
    delta_x = 0
    delta_y = 0

    # Lista que armazena as coordenadas da cobra. Cada item é um bloco.
    lista_cobra = []
    tamanho_cobra = 1

    # Posição inicial da comida, alinhada à grade do jogo
    pos_comida_x = round(random.randrange(0, largura - tamanho_bloco) / 20.0) * 20.0
    pos_comida_y = round(random.randrange(0, altura - tamanho_bloco) / 20.0) * 20.0

    while not fim_jogo:
        while perdeu_jogo:
            # Tela de "Game Over"
            tela.fill(preto)
            # Chama a função de mensagem modificada, sem argumentos
            mensagem()
            mostrar_pontuacao(tamanho_cobra - 1)
            pygame.display.update()

            for evento in pygame.event.get():
                if evento.type == pygame.KEYDOWN:
                    if evento.key == pygame.K_q:
                        # Sai do jogo
                        fim_jogo = True
                        perdeu_jogo = False
                    if evento.key == pygame.K_c:
                        # Reinicia o jogo
                        loop_jogo()

        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                fim_jogo = True
            
            if evento.type == pygame.KEYDOWN:
                if evento.key == pygame.K_LEFT or evento.key == pygame.K_a:
                    delta_x = -tamanho_bloco
                    delta_y = 0
                elif evento.key == pygame.K_RIGHT or evento.key == pygame.K_d:
                    delta_x = tamanho_bloco
                    delta_y = 0
                elif evento.key == pygame.K_UP or evento.key == pygame.K_w:
                    delta_y = -tamanho_bloco
                    delta_x = 0
                elif evento.key == pygame.K_DOWN or evento.key == pygame.K_s:
                    delta_y = tamanho_bloco
                    delta_x = 0

        # Verifica se a cobra bateu nas bordas da tela
        if pos_x >= largura or pos_x < 0 or pos_y >= altura or pos_y < 0:
            perdeu_jogo = True
        
        # Atualiza a posição da cobra
        pos_x += delta_x
        pos_y += delta_y
        
        # Desenha na tela (limpa e redesenha)
        tela.fill(preto)
        desenhar_comida([pos_comida_x, pos_comida_y])
        
        # Cria a cabeça da cobra e a adiciona à lista
        cabeca_cobra = []
        cabeca_cobra.append(pos_x)
        cabeca_cobra.append(pos_y)
        lista_cobra.append(cabeca_cobra)

        # Se o tamanho da cobra for maior que o permitido, remove o último bloco
        if len(lista_cobra) > tamanho_cobra:
            del lista_cobra[0]

        # Verifica se a cobra colidiu com ela mesma (exceto a cabeça)
        for bloco in lista_cobra[:-1]:
            if bloco == cabeca_cobra:
                perdeu_jogo = True
        
        desenhar_cobra(lista_cobra)
        mostrar_pontuacao(tamanho_cobra - 1)
        pygame.display.update()

        # Verifica se a cobra comeu a comida
        if pos_x == pos_comida_x and pos_y == pos_comida_y:
            # Gera uma nova posição para a comida
            pos_comida_x = round(random.randrange(0, largura - tamanho_bloco) / 20.0) * 20.0
            pos_comida_y = round(random.randrange(0, altura - tamanho_bloco) / 20.0) * 20.0
            tamanho_cobra += 1

        # Controla a velocidade do jogo (ticks por segundo)
        relogio.tick(velocidade_jogo)

    pygame.quit()
    quit()

loop_jogo()