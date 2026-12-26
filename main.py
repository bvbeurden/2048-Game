from vars import *
from tile import Tile
from game import Game
import pygame
import random

WINDOW = pygame.display.set_mode((WIDTH, HEIGHT + MENU_HEIGHT))
pygame.display.set_caption("2048")


def get_available_tiles(tiles):
    all_tiles = [f"{i}{j}" for i in range(ROWS) for j in range(COLS)]
    existing_tiles = tiles.keys()
    available_tiles = [rect for rect in all_tiles if rect not in existing_tiles]
    return available_tiles

def generate_tiles(tiles, game):
    nr_of_generated_tiles = random.choice(GENERATED_TILES_DIST)
        
    available_tiles = get_available_tiles(tiles)
    nr_available_tiles = len(available_tiles)

    if nr_available_tiles == 0: 
        pass
    else:
        generated_tiles = random.sample(available_tiles, min(nr_available_tiles, nr_of_generated_tiles))

        for tile_name in generated_tiles:
            value = random.randint(1,2) * 2
            row = int(tile_name[0])
            col = int(tile_name[1])

            tiles[tile_name] = Tile(value, row, col)  
            game.update_score(value)

    return tiles

def move_tiles(tiles, direction):
    updated_tiles = {}
    upgraded_tiles = []
    edge_col = 0
    edge_row = 0
    new_col = 0
    new_row = 0
    vertical = True if direction in ['up', 'down'] else False

    sorted_keys = sorted(tiles.keys())
    if direction in ["right", "down"]:
        sorted_keys = sorted_keys[::-1]
        edge_col = COLS - 1
        edge_row = ROWS - 1
    
    for key in sorted_keys:
        tile = tiles[key]
        if tile.col == edge_col and not vertical:
            updated_tiles[key] = tile
        elif tile.row == edge_row and vertical:
            updated_tiles[key] = tile
    
        else:
            tiles_in_row = [name for name in updated_tiles if name.startswith(str(tile.row)) ]
            tiles_in_col = [name for name in updated_tiles if name.endswith(str(tile.col)) ]

            if direction == 'left':
                new_col = len(tiles_in_row)
            elif direction == 'right':
                new_col = COLS - 1 - len(tiles_in_row)
            elif direction == 'up':
                new_row = len(tiles_in_col)
            elif direction == 'down':
                new_row = ROWS - 1 - len(tiles_in_col)
            
            if not vertical:
                tile.col = new_col
            elif vertical:
                tile.row = new_row

            tile.update_pos()

            updated_tiles[f"{tile.row}{tile.col}"] = tile

            if (new_col != edge_col and not vertical) or (new_row != edge_row and vertical):

                if direction == 'left':
                    next_tile_name = f"{tile.row}{tile.col-1}"
                elif direction == 'right':
                    next_tile_name = f"{tile.row}{tile.col+1}"
                elif direction == 'up':
                    next_tile_name = f"{tile.row-1}{tile.col}"
                elif direction == 'down':
                    next_tile_name = f"{tile.row+1}{tile.col}"
                
                next_tile = updated_tiles[next_tile_name]

                if next_tile_name not in upgraded_tiles and next_tile.value == tile.value:
                    next_tile.value += next_tile.value
                    updated_tiles.pop(f"{tile.row}{tile.col}")
                    upgraded_tiles.append(next_tile_name)

    return updated_tiles

def draw_menu(window, game):
    pygame.draw.rect(window, MENU_BG_COLOR, (0, HEIGHT, WIDTH, MENU_HEIGHT))

    score_text = FONT.render(str(game.score_value), 1, MENU_FONT_COLOR)
    hiscore_text = FONT.render(str(game.hiscore), 1, MENU_FONT_COLOR)
    window.blit(
        score_text,
        (
            WIDTH * 0.1,
            HEIGHT + MENU_HEIGHT / 2 - score_text.get_height() / 2,
        ),
    )

    window.blit(
        hiscore_text,
        (
            WIDTH * 0.95 - hiscore_text.get_width(),
            HEIGHT + MENU_HEIGHT / 2 - hiscore_text.get_height() / 2,
        ),
    )


def draw_grid(window):
    for row in range(1, ROWS):
        y = row * RECT_HEIGHT
        pygame.draw.line(window, OUTLINE_COLOR, (0, y), (WIDTH, y), OUTLINE_THICKNESS)

    for col in range(1, COLS):
        x = col * RECT_WIDTH
        pygame.draw.line(window, OUTLINE_COLOR, (x, 0), (x, HEIGHT), OUTLINE_THICKNESS)

    pygame.draw.rect(window, OUTLINE_COLOR, (0, 0, WIDTH, HEIGHT), OUTLINE_THICKNESS)


def draw(window, tiles, game):
    window.fill(BACKGROUND_COLOR)

    for tile in tiles.values():
        tile.draw(window)

    draw_grid(window)
    draw_menu(window, game)

    pygame.display.update()


def main(window, game):
    clock = pygame.time.Clock()
    run = True
    tiles = {}

    draw(window, tiles, game)
    pygame.time.wait(500)

    tiles = generate_tiles(tiles, game)
    while run:
        clock.tick(FPS)

        event = pygame.event.poll()
        if event.type == pygame.QUIT:
            run = False
            break

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_LEFT:
                tiles = move_tiles(tiles, "left")
            if event.key == pygame.K_RIGHT:
                tiles = move_tiles(tiles, "right")
            if event.key == pygame.K_UP:
                tiles = move_tiles(tiles, "up")
            if event.key == pygame.K_DOWN:
                tiles = move_tiles(tiles, "down")

            draw(window, tiles, game)
            pygame.time.wait(350)
            pygame.event.clear()

            tiles = generate_tiles(tiles, game)
        draw(window, tiles, game)
        
    pygame.quit()


if __name__ == "__main__":
    game = Game(ROWS, COLS)
    main(WINDOW, game)
    game.save_hiscore()