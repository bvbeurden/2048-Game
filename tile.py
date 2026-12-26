from vars import *
import pygame
import math

class Tile:
    COLORS = [
        (237, 229, 218), #2
        (238, 225, 201), #4
        (243, 178, 122), #8
        (246, 150, 101), #16
        (247, 124, 95), #32
        (247, 95, 59), #64
        (237, 208, 115), #128
        (237, 204, 99), #256
        (236, 200, 80), #512
        (237, 197, 63), #1024
        (237, 194, 46), #2048
        (181, 134, 180), #4096
        (128, 0, 128), #8192
        (96, 0, 70), #16384
    ]

    def __init__(self, value, row, col):
        self.value = value
        self.row = row
        self.col = col
        self.x = col * RECT_WIDTH
        self.y = row * RECT_HEIGHT

    def get_color(self):
        index = int(math.log2(self.value)) - 1
        return self.COLORS[index]

    def update_pos(self):
        self.x = self.col * RECT_WIDTH
        self.y = self.row * RECT_HEIGHT

    def draw(self, window):
        color = self.get_color()
        pygame.draw.rect(window, color, (self.x, self.y, RECT_WIDTH, RECT_HEIGHT))

        text = FONT.render(str(self.value), 1, FONT_COLOR)
        window.blit(
            text,
            (
                self.x + (RECT_WIDTH / 2 - text.get_width() / 2),
                self.y + (RECT_HEIGHT / 2 - text.get_height() / 2),
            ),
        )