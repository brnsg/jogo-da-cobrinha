import pygame
import random
import sys
import os

LARGURA, ALTURA = 400, 400
TAMANHO_BLOCO = 20

LINHAS = ALTURA // TAMANHO_BLOCO
COLUNAS = LARGURA // TAMANHO_BLOCO

PRETO = (0, 0, 0)
VERDE = (0, 255, 0)
VERMELHO = (255, 0, 0)
BRANCO = (255, 255, 255)

def salvar_pontuacao(nome, pontuacao):
    with open("ranking.txt", "a") as arq:
        arq.write(f"{nome};{pontuacao}\n")

def exibir_ranking():
    print("\n" + "="*40)
    print("RANKING DOS JOGADORES".center(40))
    print("="*40)

    if not os.path.isfile("ranking.txt"):
        print("Nenhuma pontuação registrada ainda.")
        print("="*40 + "\n")
        return

    with open("ranking.txt", "r") as arq:
        dados = arq.readlines()

    nomes = []
    pontuacoes = []
    
    for linha in dados:
        partes = linha.split(";")
        nomes.append(partes[0])
        pontuacoes.append(int(partes[1]))

    juntas_ordenadas = sorted(zip(pontuacoes, nomes), reverse=True)

    for p, n in juntas_ordenadas:
        print(f"Nome: {n.ljust(15)} | Pontos: {p:5d}")
    print("="*40 + "\n")

def jogo(nome):
    pygame.init()
    tela = pygame.display.set_mode((LARGURA, ALTURA))
    pygame.display.set_caption(f"Cobrinha - Jogador: {nome}")
    relogio = pygame.time.Clock()

    matriz = [[0 for _ in range(COLUNAS)] for _ in range(LINHAS)]

    cobra_pos = [[10, 10]]
    matriz[10][10] = 1 

    dx = 0
    dy = 0
    pontuacao = 0

    maca_linha = random.randrange(0, LINHAS)
    maca_coluna = random.randrange(0, COLUNAS)
    matriz[maca_linha][maca_coluna] = 2

    rodando = True

    while rodando:
        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                rodando = False

            if evento.type == pygame.KEYDOWN:
                if (evento.key == pygame.K_LEFT or evento.key == pygame.K_a) and dx == 0:
                    dx = -1
                    dy = 0
                elif (evento.key == pygame.K_RIGHT or evento.key == pygame.K_d) and dx == 0:
                    dx = 1
                    dy = 0
                elif (evento.key == pygame.K_UP or evento.key == pygame.K_w) and dy == 0:
                    dx = 0
                    dy = -1
                elif (evento.key == pygame.K_DOWN or evento.key == pygame.K_s) and dy == 0:
                    dx = 0
                    dy = 1

        if dx != 0 or dy != 0:
            nova_linha = cobra_pos[0][0] + dy
            nova_coluna = cobra_pos[0][1] + dx

            if nova_linha < 0 or nova_linha >= LINHAS or nova_coluna < 0 or nova_coluna >= COLUNAS:
                rodando = False
                break

            if matriz[nova_linha][nova_coluna] == 1:
                rodando = False
                break

            cobra_pos.insert(0, [nova_linha, nova_coluna])

            if nova_linha == maca_linha and nova_coluna == maca_coluna:
                pontuacao += 50
                
                while True:
                    maca_linha = random.randrange(0, LINHAS)
                    maca_coluna = random.randrange(0, COLUNAS)
                    if matriz[maca_linha][maca_coluna] == 0:
                        matriz[maca_linha][maca_coluna] = 2
                        break
            else:
                rabo = cobra_pos.pop()
                matriz[rabo[0]][rabo[1]] = 0

            matriz[nova_linha][nova_coluna] = 1

        tela.fill(PRETO)
        
        for i in range(LINHAS):
            for j in range(COLUNAS):
                if matriz[i][j] == 1: # Cobra
                    pygame.draw.rect(tela, VERDE, [j * TAMANHO_BLOCO, i * TAMANHO_BLOCO, TAMANHO_BLOCO, TAMANHO_BLOCO])
                elif matriz[i][j] == 2: # Maçã
                    pygame.draw.rect(tela, VERMELHO, [j * TAMANHO_BLOCO, i * TAMANHO_BLOCO, TAMANHO_BLOCO, TAMANHO_BLOCO])

        fonte = pygame.font.SysFont("helvetica", 20)
        texto = fonte.render(f"Pontos: {pontuacao}", True, BRANCO)
        tela.blit(texto, [10, 10])

        pygame.display.flip()
        relogio.tick(9)

    tela.fill(PRETO)
    fonte_fim = pygame.font.SysFont("helvetica", 30)
    texto_fim = fonte_fim.render(f"Fim de Jogo! Pontos: {pontuacao}", True, VERMELHO)
    tela.blit(texto_fim, [LARGURA/2 - texto_fim.get_width()/2, ALTURA/2 - texto_fim.get_height()/2])
    pygame.display.flip()

    pygame.time.wait(2500)
    pygame.quit()

    salvar_pontuacao(nome, pontuacao)
    exibir_ranking()

if __name__ == "__main__":
    print("="*40)
    print("JOGO DA COBRINHA".center(40))
    print("="*40)

    nome_jogador = input("Digite seu nome para jogar: ")
    jogo(nome_jogador)