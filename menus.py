# author Kevin Andreic
# author Benjamin Wall Freyne
# __version__ = "1.0.0"
#__email__   = "kevin.andreic@elev.ga.dbgy.se"
# __email__  = "benjamin.wallfreyne@elev.ga.dbgy.se"

import pygame
import math
from constants import WIDTH, HEIGHT, WHITE, YELLOW
from drawing import draw_btd_monkey

screen = None
font       = None
small_font = None
title_font = None

def set_screen(s):
    global screen
    screen = s

def set_fonts(f, sf, tf):
    global font, small_font, title_font
    font, small_font, title_font = f, sf, tf

def draw_menu():
    for row in range(HEIGHT):
        t = row / HEIGHT
        pygame.draw.line(screen,
            (int(80+t*40), int(160+t*30), int(230+t*25)),
            (0, row), (WIDTH, row))

    for cx, cy, cw, ch in [(60,40,120,50),(330,25,100,42),(580,50,140,55),(800,30,90,38)]:
        pygame.draw.ellipse(screen, (255, 255, 255), (cx, cy, cw, ch))
        pygame.draw.ellipse(screen, (240, 240, 255), (cx+15, cy-12, cw-20, ch-4))

    pygame.draw.circle(screen, (255, 230, 80),  (820, 70), 38)
    pygame.draw.circle(screen, (255, 248, 140), (820, 70), 30)
    pygame.draw.circle(screen, (255, 255, 210), (820, 70), 18)

    pygame.draw.rect(screen, (45, 150, 45), (0, HEIGHT-80, WIDTH, 80))
    pygame.draw.rect(screen, (35, 120, 35), (0, HEIGHT-80, WIDTH, 8))

    pw, ph = 600, 90
    px, py = WIDTH//2 - pw//2, 60
    pygame.draw.rect(screen, (20, 60, 20),   (px+4, py+4, pw, ph), border_radius=16)
    pygame.draw.rect(screen, (30, 90, 30),   (px, py, pw, ph), border_radius=16)
    pygame.draw.rect(screen, (80, 200, 80),  (px, py, pw, ph), 4, border_radius=16)

    title_s = title_font.render("APES vs BIRDS", True, (20, 60, 20))
    title_t = title_font.render("APES vs BIRDS", True, (120, 255, 100))
    screen.blit(title_s, (WIDTH//2 - title_t.get_width()//2 + 2, py+14))
    screen.blit(title_t, (WIDTH//2 - title_t.get_width()//2,     py+12))

    sub = font.render("Monkeys vs Evil Birds!", True, (255, 220, 80))
    screen.blit(sub, (WIDTH//2 - sub.get_width()//2, py+ph+14))

    for i, (mx, sc) in enumerate([(140, 0.65), (WIDTH//2, 0.75), (760, 0.65)]):
        draw_btd_monkey(screen, mx, HEIGHT-55, scale=sc,
                        headband_color=(200, 30, 30) if i == 1 else None,
                        is_gorilla=(i == 2))

    sb = pygame.Rect(WIDTH//2-110, 190, 220, 64)
    pygame.draw.rect(screen, (10, 100, 10),  (sb.x+4, sb.y+4, sb.w, sb.h), border_radius=14)
    pygame.draw.rect(screen, (40, 180, 40),  sb, border_radius=14)
    pygame.draw.rect(screen, (160, 255, 160), sb, 4, border_radius=14)
    st = font.render("START GAME", True, WHITE)
    screen.blit(st, (WIDTH//2 - st.get_width()//2, sb.y+18))

    ip_w, ip_h = 500, 158
    ip_x, ip_y = WIDTH//2 - ip_w//2, 270
    pygame.draw.rect(screen, (20, 50, 20),  (ip_x, ip_y, ip_w, ip_h), border_radius=12)
    pygame.draw.rect(screen, (60, 130, 60), (ip_x, ip_y, ip_w, ip_h), 2, border_radius=12)

    lines = [
        "Place banana trees to generate sun",
        "Dart monkeys shoot arrows at birds",
        "Upgrade dart -> double dart (100 sun)",
        "Gorilla blocks enemies - very tough!",
        "Defend vs Robins, Swallows & Condors",
    ]
    for i, text in enumerate(lines):
        row_y = ip_y + 14 + i*27
        pygame.draw.circle(screen, (100, 200, 100), (ip_x + 14, row_y + 8), 4)
        it = small_font.render(text, True, (200, 240, 200))
        screen.blit(it, (ip_x + 26, row_y))

    esc = small_font.render("ESC = Pause", True, (160, 200, 160))
    screen.blit(esc, (WIDTH//2 - esc.get_width()//2, ip_y+ip_h+10))

    return sb

def draw_pause_menu():
    ov = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
    ov.fill((0, 0, 0, 170))
    screen.blit(ov, (0, 0))

    pw, ph = 340, 360
    px, py = WIDTH//2 - pw//2, HEIGHT//2 - ph//2
    pygame.draw.rect(screen, (25, 25, 60),    (px+4, py+4, pw, ph), border_radius=18)
    pygame.draw.rect(screen, (40, 40, 100),   (px, py, pw, ph), border_radius=18)
    pygame.draw.rect(screen, (120, 120, 220), (px, py, pw, ph), 4, border_radius=18)

    pt = title_font.render("PAUSED", True, WHITE)
    screen.blit(pt, (WIDTH//2 - pt.get_width()//2, py+22))

    rb = pygame.Rect(WIDTH//2-100, py+108, 200, 58)
    pygame.draw.rect(screen, (20, 130, 20),  (rb.x+3, rb.y+3, rb.w, rb.h), border_radius=12)
    pygame.draw.rect(screen, (40, 190, 40),  rb, border_radius=12)
    pygame.draw.rect(screen, WHITE, rb, 3, border_radius=12)
    rt = font.render("RESUME", True, WHITE)
    screen.blit(rt, (WIDTH//2 - rt.get_width()//2, rb.y+16))

    rst = pygame.Rect(WIDTH//2-100, py+186, 200, 58)
    pygame.draw.rect(screen, (140, 100, 10), (rst.x+3, rst.y+3, rst.w, rst.h), border_radius=12)
    pygame.draw.rect(screen, (210, 160, 20), rst, border_radius=12)
    pygame.draw.rect(screen, WHITE, rst, 3, border_radius=12)
    rstt = font.render("RESTART", True, WHITE)
    screen.blit(rstt, (WIDTH//2 - rstt.get_width()//2, rst.y+16))

    mb = pygame.Rect(WIDTH//2-100, py+264, 200, 58)
    pygame.draw.rect(screen, (130, 20, 20), (mb.x+3, mb.y+3, mb.w, mb.h), border_radius=12)
    pygame.draw.rect(screen, (200, 50, 50), mb, border_radius=12)
    pygame.draw.rect(screen, WHITE, mb, 3, border_radius=12)
    mt = font.render("MAIN MENU", True, WHITE)
    screen.blit(mt, (WIDTH//2 - mt.get_width()//2, mb.y+16))

    return rb, rst, mb
