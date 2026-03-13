# author Kevin Andreic
# author Benjamin Wall Freyne
# __version__ = "1.0.0"
#__email__   = "kevin.andreic@elev.ga.dbgy.se"
# __email__  = "benjamin.wallfreyne@elev.ga.dbgy.se"

import pygame
import sys
from constants import WIDTH, HEIGHT, FPS, MENU, PLAYING, PAUSED
import entities
import game as game_module
import menus

def main():
    pygame.init()
    pygame.mixer.init()

    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption("APES vs Birds")
    clock = pygame.time.Clock()

    font       = pygame.font.Font(None, 36)
    small_font = pygame.font.Font(None, 24)
    title_font = pygame.font.Font(None, 72)

    entities.set_screen(screen)
    game_module.set_screen(screen)
    game_module.set_fonts(font, small_font, title_font)
    menus.set_screen(screen)
    menus.set_fonts(font, small_font, title_font)

    game_state   = MENU
    game         = game_module.Game()
    retry_button = None

    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    if   game_state == PLAYING: game_state = PAUSED
                    elif game_state == PAUSED:  game_state = PLAYING
            elif event.type == pygame.MOUSEBUTTONDOWN:
                if game_state == MENU:
                    if menus.draw_menu().collidepoint(event.pos):
                        game = game_module.Game()
                        game_state = PLAYING
                elif game_state == PAUSED:
                    rb, rst, mb = menus.draw_pause_menu()
                    if rb.collidepoint(event.pos):
                        game_state = PLAYING
                    elif rst.collidepoint(event.pos):
                        game = game_module.Game()
                        game_state = PLAYING
                    elif mb.collidepoint(event.pos):
                        game = game_module.Game()
                        game_state = MENU
                elif game_state == PLAYING:
                    if game.game_over and retry_button and retry_button.collidepoint(event.pos):
                        game = game_module.Game()
                        retry_button = None
                    elif not game.game_over:
                        game.handle_click(event.pos)

        if   game_state == MENU:
            menus.draw_menu()
        elif game_state == PAUSED:
            game.draw()
            menus.draw_pause_menu()
        elif game_state == PLAYING:
            game.update()
            retry_button = game.draw()

        pygame.display.flip()
        clock.tick(FPS)

    pygame.quit()
    sys.exit()

if __name__ == "__main__":
    main()
