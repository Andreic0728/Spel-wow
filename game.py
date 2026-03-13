# author Kevin Andreic
# author Benjamin Wall Freyne
# __version__ = "1.0.0"
#__email__   = "kevin.andreic@elev.ga.dbgy.se"
# __email__  = "benjamin.wallfreyne@elev.ga.dbgy.se"

import pygame
import math
import random
from constants import (
    WIDTH, HEIGHT, GRID_SIZE, ROWS, COLS,
    GREEN, YELLOW, WHITE, BLACK, RED
)
from entities import (
    Sun, BananaTree, DartMonkey, DoubleDartMonkey, Gorilla,
    Arrow, LawnMower, Bird
)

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

class Game:
    HUD_H      = 90
    GRID_TOP   = HUD_H + 10
    GRID_LEFT  = (WIDTH - COLS * GRID_SIZE) // 2
    CARD_W, CARD_H, CARD_GAP = 72, 80, 8
    _total_cards  = 6
    CARDS_TOTAL_W = _total_cards * CARD_W + (_total_cards - 1) * CARD_GAP
    CARDS_X0      = (WIDTH - CARDS_TOTAL_W) // 2
    CARDS_Y       = (HUD_H - CARD_H) // 2

    def __init__(self):
        self.sun = 200
        self.towers = []; self.birds = []; self.arrows = []
        self.suns   = []; self.lawn_mowers = []
        self.selected_plant  = None
        self.selected_action = None
        self.bird_spawn_timer = 0
        self.game_over = False
        self.wave = 1
        self.birds_this_wave = 0
        self.birds_per_wave  = 15
        self.wave_complete = False
        self.wave_timer    = 0
        self.total_birds_spawned = 0
        for row in range(ROWS):
            self.lawn_mowers.append(LawnMower(row))

    def spawn_bird(self):
        if self.birds_this_wave >= self.birds_per_wave:
            return
        row  = random.randint(0, ROWS-1)
        rand = random.random()
        if   self.wave == 1: zt = "robin"
        elif self.wave == 2: zt = "swallow" if rand < 0.3 else "robin"
        elif self.wave == 3: zt = "condor" if rand < 0.2 else ("swallow" if rand < 0.5 else "robin")
        else:                zt = "condor" if rand < 0.25 else ("swallow" if rand < 0.6 else "robin")
        self.birds.append(Bird(row, self.wave, zt))
        self.birds_this_wave     += 1
        self.total_birds_spawned += 1

    def update(self):
        if self.game_over:
            return

        if self.birds_this_wave >= self.birds_per_wave and not self.birds:
            if not self.wave_complete:
                self.wave_complete = True
                self.wave_timer    = 180

        if self.wave_complete:
            self.wave_timer -= 1
            if self.wave_timer <= 0:
                self.wave += 1
                self.birds_per_wave  = 15 + (self.wave-1)*5
                self.birds_this_wave = 0
                self.wave_complete     = False

        if not self.wave_complete:
            self.bird_spawn_timer += 1
            sr = max(200-(self.wave-1)*20, 60)
            if self.bird_spawn_timer >= sr:
                self.bird_spawn_timer = 0
                self.spawn_bird()

        for p in self.towers[:]:
            if isinstance(p, BananaTree):
                s = p.update()
                if s: self.suns.append(s)
            elif isinstance(p, (DartMonkey, DoubleDartMonkey)):
                arrow = p.update(self.birds)
                if arrow: self.arrows.append(arrow)
            if p.health <= 0:
                self.towers.remove(p)

        for z in self.birds[:]:
            z.eating = False
            for p in self.towers:
                if z.row == p.row and abs(z.x - p.x) < 50:
                    z.eating   = True
                    p.health  -= 0.8
                    break
            z.update()
            if z.x < (WIDTH - COLS * GRID_SIZE) // 2 - 20:
                self.game_over = True
            if z.health <= 0:
                self.sun += z.reward
                self.birds.remove(z)

        for arrow in self.arrows[:]:
            arrow.update()
            for bird in self.birds:
                if arrow.row == bird.row and abs(arrow.x-bird.x) < 30 and abs(arrow.y-bird.y) < 30:
                    bird.health -= arrow.damage
                    if arrow in self.arrows:
                        self.arrows.remove(arrow)
                    break
            if arrow.x > WIDTH and arrow in self.arrows:
                self.arrows.remove(arrow)

        for mower in self.lawn_mowers[:]:
            if not mower.active:
                mower.update()
                if mower.x > WIDTH + 100:
                    self.lawn_mowers.remove(mower)
                continue
            for bird in self.birds:
                gl = (WIDTH - COLS * GRID_SIZE) // 2
                if z.row == mower.row and z.x < gl + 30 and mower.active:
                    mower.active = False
                    break
            if not mower.active:
                mower.update()
                for z in self.birds[:]:
                    if mower.row == z.row and abs(mower.x-z.x) < 50 and z not in mower.hit_birds:
                        z.health -= mower.damage
                        mower.hit_birds.append(z)

        for s in self.suns[:]:
            s.update()
            if s.lifetime <= 0:
                self.suns.remove(s)

    def _card_rect(self, idx):
        x = self.CARDS_X0 + idx * (self.CARD_W + self.CARD_GAP)
        return pygame.Rect(x, self.CARDS_Y, self.CARD_W, self.CARD_H)

    def draw(self):

        for row in range(HEIGHT):
            t = row / HEIGHT
            r = int(100 + t*40)
            g = int(180 + t*26)
            b = int(240 + t*15)
            pygame.draw.line(screen, (r, g, min(255, b)), (0, row), (WIDTH, row))

        for cx, cy, cw, ch in [(80,30,110,44),(340,18,95,38),(620,35,130,50),(820,22,80,32)]:
            pygame.draw.ellipse(screen, (255, 255, 255), (cx, cy, cw, ch))
            pygame.draw.ellipse(screen, (240, 240, 240), (cx+10, cy-10, cw-20, ch))

        pygame.draw.circle(screen, (255, 230, 80),  (820, 55), 32)
        pygame.draw.circle(screen, (255, 245, 130), (820, 55), 26)
        pygame.draw.circle(screen, (255, 255, 200), (820, 55), 18)

        GL = self.GRID_LEFT
        GT = self.GRID_TOP
        GW = COLS * GRID_SIZE
        GH = ROWS * GRID_SIZE

        pygame.draw.rect(screen, (30, 100, 30), (GL-4, GT-4, GW+8, GH+8), border_radius=4)
        for i in range(ROWS):
            c = (48, 148, 48) if i % 2 == 0 else (55, 165, 55)
            pygame.draw.rect(screen, c, (GL, GT + i*GRID_SIZE, GW, GRID_SIZE))

        mx, my = pygame.mouse.get_pos()
        if (self.selected_action == "plant" and self.selected_plant and
                GL <= mx < GL+GW and GT <= my < GT+GH):
            hc = (mx - GL) // GRID_SIZE
            hr = (my - GT) // GRID_SIZE
            hs = pygame.Surface((GRID_SIZE, GRID_SIZE), pygame.SRCALPHA)
            hs.fill((255, 255, 100, 60))
            screen.blit(hs, (GL + hc*GRID_SIZE, GT + hr*GRID_SIZE))

        for i in range(ROWS + 1):
            pygame.draw.line(screen, (40, 120, 40),
                             (GL, GT + i*GRID_SIZE), (GL+GW, GT + i*GRID_SIZE), 1)
        for i in range(COLS + 1):
            pygame.draw.line(screen, (40, 120, 40),
                             (GL + i*GRID_SIZE, GT), (GL + i*GRID_SIZE, GT+GH), 1)

        pygame.draw.rect(screen, (30, 90, 30),  (0,    GT, GL,       GH))
        pygame.draw.rect(screen, (80, 30, 30),  (GL+GW, GT, WIDTH-GL-GW, GH))
        lbl = small_font.render("DEFENCE", True, (160, 220, 160))
        screen.blit(lbl, (GL//2 - lbl.get_width()//2, GT + GH//2 - 8))
        rlbl = small_font.render("DANGER", True, (255, 160, 160))
        screen.blit(rlbl, (GL+GW + (WIDTH-GL-GW)//2 - rlbl.get_width()//2, GT + GH//2 - 8))

        for mower in self.lawn_mowers: mower.draw()
        for p in self.towers:        p.draw()
        for bird in self.birds:       bird.draw()
        for arrow in self.arrows:        arrow.draw()
        for s in self.suns:          s.draw()

        for row in range(self.HUD_H):
            t  = row / self.HUD_H
            r_ = int(90  + t*30)
            g_ = int(55  + t*20)
            b_ = int(15  + t*10)
            pygame.draw.line(screen, (r_, g_, b_), (0, row), (WIDTH, row))
        pygame.draw.line(screen, (200, 150, 70), (0, 0),            (WIDTH, 0),            3)
        pygame.draw.line(screen, (180, 130, 55), (0, 1),            (WIDTH, 1),            2)
        pygame.draw.line(screen, (60,  35,  8),  (0, self.HUD_H-3), (WIDTH, self.HUD_H-3), 2)
        pygame.draw.line(screen, (40,  20,  4),  (0, self.HUD_H-1), (WIDTH, self.HUD_H-1), 2)

        sun_x = self.CARDS_X0 - 90
        sun_y = self.CARDS_Y
        sun_w, sun_h = 82, self.CARD_H
        pygame.draw.rect(screen, (100, 62, 14),  (sun_x, sun_y, sun_w, sun_h), border_radius=10)
        pygame.draw.rect(screen, (200, 145, 55), (sun_x, sun_y, sun_w, sun_h), 3, border_radius=10)
        ic = (sun_x + sun_w//2, sun_y + 26)
        pygame.draw.circle(screen, (255, 200, 0),   ic, 18)
        pygame.draw.circle(screen, (255, 225, 50),  ic, 14)
        pygame.draw.circle(screen, (255, 250, 160), ic, 8)
        sun_txt    = font.render(str(self.sun), True, (255, 255, 100))
        shadow_txt = font.render(str(self.sun), True, (80, 50, 0))
        screen.blit(shadow_txt, (sun_x + sun_w//2 - sun_txt.get_width()//2 + 1, sun_y + 47))
        screen.blit(sun_txt,    (sun_x + sun_w//2 - sun_txt.get_width()//2,     sun_y + 46))

        wave_x = self.CARDS_X0 + self.CARDS_TOTAL_W + 10
        wave_y = self.CARDS_Y
        wave_w = WIDTH - wave_x - 8
        pygame.draw.rect(screen, (30, 30, 80),    (wave_x, wave_y, wave_w, self.CARD_H), border_radius=10)
        pygame.draw.rect(screen, (120, 120, 220), (wave_x, wave_y, wave_w, self.CARD_H), 3, border_radius=10)
        wt = font.render(f"Wave {self.wave}", True, WHITE)
        screen.blit(wt, (wave_x + wave_w//2 - wt.get_width()//2, wave_y + 8))
        if self.wave_complete:
            ct = small_font.render("CLEARED!", True, (100, 255, 100))
            screen.blit(ct, (wave_x + wave_w//2 - ct.get_width()//2, wave_y + 40))
        else:
            rem = self.birds_per_wave - self.birds_this_wave
            et  = small_font.render(f"{len(self.birds)} active  {rem} left", True, (200, 200, 255))
            screen.blit(et, (wave_x + wave_w//2 - et.get_width()//2, wave_y + 42))

        PLANT_CARDS = [
            ("sunflower",  "plant", "50",  (200,180,60), (255,235,90)),
            ("peashooter", "plant", "100", (140,100,45), (185,140,80)),
            ("repeater",   "plant", "200", (100, 58,16), (140, 95,45)),
            ("wallnut",    "plant", "75",  ( 70, 44,12), (110, 72,28)),
        ]
        ACTION_CARDS = [
            ("sell",    "sell",    "50%", (160, 50, 50), (220, 90, 90)),
            ("upgrade", "upgrade", "100", ( 50, 50,160), ( 90, 90,220)),
        ]
        all_cards = PLANT_CARDS + ACTION_CARDS
        for idx, entry in enumerate(all_cards):
            name, action, cost, c_norm, c_sel = entry
            is_plant = (action == "plant")
            sel = (self.selected_action == action and
                   (not is_plant or self.selected_plant == name))
            rect = self._card_rect(idx)

            pygame.draw.rect(screen, c_sel if sel else c_norm, rect, border_radius=9)
            inner = rect.inflate(-6, -6)
            pygame.draw.rect(screen, tuple(min(255, c+30) for c in (c_sel if sel else c_norm)),
                             inner, border_radius=7)
            border_col = (255, 240, 100) if sel else (180, 130, 50)
            pygame.draw.rect(screen, border_col, rect, 3 if sel else 2, border_radius=9)

            mx2, my2 = rect.centerx, rect.y + 26

            if name == "sunflower":
                pygame.draw.rect(screen, (110, 70, 25), (mx2-3, my2-4, 6, 16))
                pygame.draw.circle(screen, (50, 160, 50), (mx2, my2-4), 11)
                pygame.draw.arc(screen, YELLOW, (mx2-6, my2+1, 12, 7), 0, math.pi, 3)

            elif name == "wallnut":
                pygame.draw.circle(screen, (55, 30, 8), (mx2, my2-2), 13)
                pygame.draw.ellipse(screen, (120, 75, 30), (mx2-8, my2-9, 16, 11))
                pygame.draw.line(screen, BLACK, (mx2-11, my2-11), (mx2-5, my2-8), 2)
                pygame.draw.line(screen, BLACK, (mx2+5,  my2-8),  (mx2+11, my2-11), 2)
                pygame.draw.rect(screen, (55, 30, 8), (mx2-20, my2-5, 9, 7), border_radius=2)
                pygame.draw.rect(screen, (55, 30, 8), (mx2+11, my2-5, 9, 7), border_radius=2)

            elif name in ("peashooter", "repeater"):
                from constants import M_BODY, M_FACE, M_EYE_W
                pygame.draw.circle(screen, M_BODY,  (mx2, my2-5), 11)
                pygame.draw.ellipse(screen, M_FACE,  (mx2-8, my2-12, 16, 10))
                pygame.draw.circle(screen, M_EYE_W, (mx2-4, my2-8), 4)
                pygame.draw.circle(screen, BLACK,    (mx2-4, my2-8), 2)
                pygame.draw.circle(screen, M_EYE_W, (mx2+4, my2-8), 4)
                pygame.draw.circle(screen, BLACK,    (mx2+4, my2-8), 2)
                if name == "repeater":
                    pygame.draw.arc(screen, (220, 30, 30), (mx2-10, my2-17, 20, 9), 0, math.pi, 3)
                pygame.draw.line(screen, (150, 100, 40), (mx2+9, my2-3), (mx2+20, my2-3), 2)
                pygame.draw.polygon(screen, (160, 160, 180),
                    [(mx2+21, my2-3), (mx2+16, my2-6), (mx2+16, my2)])

            elif name == "sell":
                pygame.draw.circle(screen, YELLOW, (mx2, my2-2), 13)
                pygame.draw.circle(screen, (200, 160, 0), (mx2, my2-2), 10)
                screen.blit(small_font.render("$", True, YELLOW), (mx2-5, my2-11))

            elif name == "upgrade":
                pygame.draw.polygon(screen, (100, 200, 255), [
                    (mx2, my2-16), (mx2-10, my2-6), (mx2-5, my2-6),
                    (mx2-5, my2+8), (mx2+5, my2+8), (mx2+5, my2-6), (mx2+10, my2-6)
                ])

            pygame.draw.line(screen, (0, 0, 0),
                (rect.x+6, rect.y+46), (rect.right-6, rect.y+46), 1)

            lbl_txt = {
                "sunflower": "Banana", "peashooter": "Dart", "repeater": "Double",
                "wallnut": "Gorilla", "sell": "Sell", "upgrade": "Upgrade"
            }.get(name, name)
            lt = small_font.render(lbl_txt, True, WHITE)
            screen.blit(lt, (rect.centerx - lt.get_width()//2, rect.y + 48))

            if cost:
                ct2 = small_font.render(f"Sun {cost}", True, YELLOW)
                screen.blit(ct2, (rect.centerx - ct2.get_width()//2, rect.y + 63))

        if self.game_over:
            ov = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
            ov.fill((0, 0, 0, 160))
            screen.blit(ov, (0, 0))
            pw, ph = 380, 220
            px, py = WIDTH//2 - pw//2, HEIGHT//2 - ph//2
            pygame.draw.rect(screen, (40, 10, 10),   (px, py, pw, ph), border_radius=16)
            pygame.draw.rect(screen, (200, 50, 50),  (px, py, pw, ph), 4, border_radius=16)
            dt = title_font.render("DEFEATED", True, RED)
            screen.blit(dt, (WIDTH//2 - dt.get_width()//2, py + 20))
            st = font.render(f"Survived {self.wave} wave(s)", True, WHITE)
            screen.blit(st, (WIDTH//2 - st.get_width()//2, py + 100))
            rb = pygame.Rect(WIDTH//2 - 90, py + 148, 180, 52)
            pygame.draw.rect(screen, (50, 160, 50), rb, border_radius=12)
            pygame.draw.rect(screen, WHITE, rb, 3, border_radius=12)
            rt = font.render("PLAY AGAIN", True, WHITE)
            screen.blit(rt, (WIDTH//2 - rt.get_width()//2, rb.y + 12))
            return rb
        return None

    def handle_click(self, pos):
        x, y = pos
        GL = self.GRID_LEFT
        GT = self.GRID_TOP

        for s in self.suns[:]:
            if math.hypot(s.x-x, s.y-y) < s.radius + 5:
                self.sun += 25
                self.suns.remove(s)
                return

        PLANT_NAMES = ["sunflower", "peashooter", "repeater", "wallnut", "sell", "upgrade"]
        for idx, name in enumerate(PLANT_NAMES):
            if self._card_rect(idx).collidepoint(pos):
                if name == "sell":
                    self.selected_action = "sell";    self.selected_plant = None
                elif name == "upgrade":
                    self.selected_action = "upgrade"; self.selected_plant = None
                else:
                    self.selected_plant  = name
                    self.selected_action = "plant"
                return

        GW = COLS * GRID_SIZE
        GH = ROWS * GRID_SIZE
        if GL <= x < GL+GW and GT <= y < GT+GH:
            col  = (x - GL) // GRID_SIZE
            row  = (y - GT) // GRID_SIZE
            here = next((p for p in self.towers if p.row == row and p.col == col), None)

            if self.selected_action == "sell" and here:
                self.sun += {BananaTree:25, DartMonkey:50, DoubleDartMonkey:100, Gorilla:38}.get(type(here), 0)
                self.towers.remove(here)
                return

            if self.selected_action == "upgrade" and here:
                if isinstance(here, DartMonkey) and self.sun >= 100:
                    self.towers.remove(here)
                    self.towers.append(DoubleDartMonkey(here.row, here.col))
                    self.sun -= 100
                return

            if self.selected_action == "plant" and self.selected_plant and not here:
                pm = {
                    "sunflower":  (BananaTree,  50),
                    "peashooter": (DartMonkey, 100),
                    "repeater":   (DoubleDartMonkey,   200),
                    "wallnut":    (Gorilla,    75),
                }
                cls, cost = pm.get(self.selected_plant, (None, 0))
                if cls and self.sun >= cost:
                    self.towers.append(cls(row, col))
                    self.sun -= cost
