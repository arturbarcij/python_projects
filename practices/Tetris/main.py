#Tetris Game from Scratch
# Plan to build a Tetris:
'''
1. Board: 10 Columns, 20 rows "." is empty. A locked block is "#".
rows returns a copy, the same idea as look.

2. One piece. Start with the T. It stores sa position and four offsets.
cells adds the position to each offset, so a T at (4, 0) occupies 
(4, 0), (3, 0), (5, 0) and (4, 1). y grows demand as it did in the Vault

3. Move
4. Rotate
5. Collision & lock
6. Line clear
7. The bag
8. Play
'''

'''
System Desing Principles:
rotation center
entity component system
physics engine
render
events should change properties, not change action
event engine loop
'''
# Imports
from re import X
import pygame
import random
import sys

pygame.init()

#Constant variables
WIDTH, HEIGTH = 300, 500
FPS = 35
CELL = 20
ROWS = (HEIGTH - 120) // 120
COLS = WIDTH // HEIGTH

# Game settings ~ screen, clock, title
SCREEN = pygame.display.set_mode((WIDTH, HEIGTH))
clock = pygame.time.Clock()
pygame.display.set_caption("Tetris")

# Colours
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
BG_COLOR = (31, 25, 76)
GRID = (31, 25, 132)
WIN = (50, 230, 50)
LOSE = (252, 91, 122)

# Block images can be loaded here once Assets/1.png and the others exist.
ASSETS = {}

# Fonts
font = pygame.font.SysFont("verdana", 50)
font2 = pygame.font.SysFont("verdana", 15)


class Shape:
    VERSION = {
        'I': [[1, 5, 9, 13], [4, 5, 6, 7]],
        'Z': [[4, 5, 9, 10], [2, 6, 5, 9]],
        'S': [[6, 7, 9, 10], [1, 5, 6, 10]],
        'L': [[1, 2, 5, 9], [0, 4, 5, 6], [1, 5, 9, 8], [4, 5, 6, 10]],
        'J': [[1, 2, 6, 10], [5, 6, 7, 9], [2, 6, 10, 11], [3, 5, 6, 7]],
        'T': [[1, 4, 5, 6], [1, 4, 5, 9], [4, 5, 6, 9], [1, 5, 6, 9]],
        'O': [[1, 2, 5, 6]]
    }
    SHAPES = ['I', 'Z', 'S', 'L', 'J', 'T', 'O']

    # Constructor

    def __init__(self, x, y):
        self._x = X
        self._y = y
        self.type = random.choice[self.SHAPES]
        self.color = random.randint(1,4)
        self.orientation = 0

    # Image - Choose correct image
    def image(self):
        return self.image(self.orientation)
    # rotate
    def rotate(self):
        self.orientation = (self.orientation + 1) % len(self.shape)

# Game Class
class Tetris:
    # Constructor
    def __init__(self, rows, cols):
        self.rows = rows
        self.cols = cols
        self.score = 0
        self.level  = 0
        self.grid = [[0 for j in range(cols)] for i in range(rows)]
        self.next = None
        self.end = False


    # Make Grid
    def make_grid(self):
        for i in range(self.rows + 1):
            pygame.draw.line(SCREEN, GRID, (0,CELL+i), (WIDTH,CELL*i))
        for j in range(self.cols + 1):
            pygame.draw.line(SCREEN, GRID, (CELL*j, 0), (CELL*j, HEIGTH-120))

    # Make new shape
    def new_shape(self):
        if not self.next:
            self.next = Shape(5, 0)
        self.figure = self.next
        self.next = Shape(5, 0)






# Main Game Loop
def main():
    tetris = Tetris(ROWS, COLS)
    run = True
    while run:
        SCREEN.fill(BG_COLOR)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                run = False
                sys.exit()

        tetris.make_grid()

        # Show Shape on Game Screen
        for i in range(ROWS):
            for j in range(COLS):
                if (i * 4 + j) in tetris.figure.image():
                    shape = ASSETS[tetris.figure.color]
                    x = CELL * (tetris.figure.x + i)
                    y = CELL * (tetris.figure.y + j)
                    SCREEN.blit(shape, (x,y))
                    pygame.draw.rect(SCREEN, WHITE, (x,y,CELL,CELL),1)

        pygame.display.update()
        clock.tick(FPS)

if __name__ == "__main__":
    main()
