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

print(screen)

running = True

    