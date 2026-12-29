import pygame
pygame.init()
FONT = pygame.font.SysFont("Helvetica", 40, bold=True)

FPS = 60

WIDTH = 600
HEIGHT = 600
MENU_HEIGHT = 100

ROWS = 3
COLS = 3

RECT_HEIGHT = HEIGHT // ROWS
RECT_WIDTH = WIDTH // COLS

OUTLINE_COLOR = (187, 173, 160)
OUTLINE_THICKNESS = 10
BACKGROUND_COLOR = (205, 192, 180)
FONT_COLOR = (119, 110, 101)

MENU_BG_COLOR = (240, 240, 240)
MENU_FONT_COLOR = (100, 100, 100)
WHITE = (0, 0, 0)

GENERATED_TILES_DIST = [1,1,1,2,2,3]

# controls
LEFT_KEYS = [pygame.K_LEFT, pygame.K_a]
RIGHT_KEYS = [pygame.K_RIGHT, pygame.K_d]
UP_KEYS = [pygame.K_UP, pygame.K_w]
DOWN_KEYS = [pygame.K_DOWN, pygame.K_s]
MOVE_KEYS = LEFT_KEYS + RIGHT_KEYS + UP_KEYS + DOWN_KEYS
RESET_KEYS = [pygame.K_SPACE, pygame.K_RETURN]
QUIT_KEYS = [pygame.K_ESCAPE]