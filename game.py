import sys
import pygame
import numpy as np

pygame.init()

# Colors

WHITE = (255,255,255)
BLACK = (0,0,0)
RED = (255,0,0)
GREEN = (0,255,0)       
GREY = (180,180,180)

# Dimensions

WIDTH = 300
HEIGHT = 300
LINE_WIDTH = 5
BOARD_ROWS= 3
BOARD_COLS = 3
SQUARE_SIZE = WIDTH // BOARD_COLS
CIRCLE_RADIUS = SQUARE_SIZE // 3
CIRCLE_WIDTH = 15
CROSS_WIDTH = 25

screen = pygame.display.set_mode((WIDTH,HEIGHT))
pygame.display.set_caption("le bhaiyee")

screen.fill(BLACK)

board = np.zeros((BOARD_ROWS,BOARD_COLS))

def draw_lines(color = WHITE):
    for i in range(1,BOARD_ROWS):
        pygame.draw.line(screen, color, (0,SQUARE_SIZE*i),(WIDTH,SQUARE_SIZE*i))
        pygame.draw.line(screen,color, (SQUARE_SIZE*i,0),(SQUARE_SIZE*i,HEIGHT))    


def draw_figures(color = WHITE):
    for row in range(BOARD_ROWS):
        for col in range(BOARD_COLS):
            if board[row][col] == 1:
                pygame.draw.circle(screen,color,((SQUARE_SIZE //2+ col * SQUARE_SIZE),( SQUARE_SIZE // 2+ row * SQUARE_SIZE)), CIRCLE_RADIUS , CIRCLE_WIDTH)
            elif board[row][col]==2:
                pygame.draw.line(screen,color, ( SQUARE_SIZE // 4 + SQUARE_SIZE*col,SQUARE_SIZE//4+SQUARE_SIZE*row),(col*SQUARE_SIZE + 3 * SQUARE_SIZE // 4, row*SQUARE_SIZE + 3* SQUARE_SIZE //4),CROSS_WIDTH)
                pygame.draw.line(screen,color, (col*SQUARE_SIZE + 3 * SQUARE_SIZE // 4, row*SQUARE_SIZE +SQUARE_SIZE//4), (SQUARE_SIZE // 4 + SQUARE_SIZE*col , 3 * SQUARE_SIZE//4+SQUARE_SIZE*row),CROSS_WIDTH)  




def mark_space(row,col,player):
    board[row][col]= player


def available_space(row,col):
    return board[row][col] == 0


def if_board_full(checkBoard = board):
    for row in range(BOARD_ROWS):
        for col in range(BOARD_COLS):
            if checkBoard[row][col] ==0:
                return False
    return True
        

def check_win(player,checkBoard = board):
    for col in range(BOARD_COLS):
        if checkBoard[0][col] == player and checkBoard[1][col]==player and checkBoard[2][col] ==player:
            return True
    
    for row in range(BOARD_ROWS):
        if checkBoard[row][0] == player and checkBoard[row][1]==player and checkBoard[row][2] ==player:
            return True
    
    if checkBoard[0][0]==player and checkBoard[1][1]==player and checkBoard[2][2]==player:
        return True
    
    if checkBoard[0][2]==player and checkBoard[1][1]==player and checkBoard[2][0]==player:
        return True
    
    return False




def minimax(minimax_board, depth , isMaximizing):
    if check_win(2,minimax_board):
        return float('inf')
    if check_win(1,minimax_board):
        return float('-inf')
    elif if_board_full(minimax_board):
        return 0
    

    if isMaximizing:
        bestScore = -1000
        for row in range(BOARD_ROWS):
            for col in range(BOARD_COLS):
                if minimax_board[row][col] ==0:
                    minimax_board[row][col]=2
                    score = minimax(minimax_board,depth+1,isMaximizing=False)
                    minimax_board[row][col] =0
                    bestScore = max(bestScore,score)
        return bestScore

    else:
        bestScore = 1000
        for row in range(BOARD_ROWS):
            for col in range(BOARD_COLS):
                if minimax_board[row][col] ==0:
                    minimax_board[row][col]=1
                    score = minimax(minimax_board,depth+1,isMaximizing=True)
                    minimax_board[row][col] =0
                    bestScore = min(bestScore,score)
        return bestScore
    

def best_move():
    best_score = -1000
    move = (-1,-1)

    for row in range(BOARD_ROWS):
        for col in range(BOARD_COLS):
            if board[row][col] == 0:
                board[row][col]=2
                score = minimax(board,0,False)
                board[row][col]=0
                if score>best_score:
                    best_score = score
                    move = (row,col)

    if move !=(-1,-1):
        mark_space(move[0],move[1],2)
        return True
    return False    
        

def restart_game():
    screen.fill(BLACK)
    draw_lines()
    for row in range(BOARD_ROWS):
        for col in range(BOARD_COLS):
            board[row][col]=0



draw_lines()

player =1
game_over = False

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            sys.exit()
        
        if event.type == pygame.MOUSEBUTTONDOWN and not game_over:
            mouseX = event.pos[0] // SQUARE_SIZE
            mouseY = event.pos[1] //SQUARE_SIZE

            if available_space(mouseY,mouseX):
                mark_space(mouseY,mouseX,player)
                if check_win(player):
                    game_over=True
                player = player%2 +1

                if not game_over:
                    if  best_move():
                        if check_win(2):
                            game_over = True
                        player = player%2 +1
                
                if not game_over:
                    if if_board_full():
                        game_over = True
            
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_r:
                restart_game()
                game_over = False
                player =1
    
    if not game_over:
        draw_figures()
    else:
        if check_win(1):
            draw_figures(GREEN)
            draw_lines(GREEN)
        elif check_win(2):
            draw_lines(RED)
            draw_figures(RED)
        else:
            draw_figures(GREY)
            draw_lines(GREY)
    
    pygame.display.update()
        

