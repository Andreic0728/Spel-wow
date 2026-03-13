# author Kevin Andreic
# author Benjamin Wall Freyne
# __version__ = "1.0.0"
#__email__   = "kevin.andreic@elev.ga.dbgy.se"
# __email__  = "benjamin.wallfreyne@elev.ga.dbgy.se"

import pygame
import math
import random
from constants import (
    WIDTH, GRID_SIZE, ROWS, COLS,
    GREEN, YELLOW, WHITE, BLACK, RED,
    M_BODY, M_BODY_DARK, M_FACE, M_EYE_W, M_OUTLINE
)
from entities import draw_btd_monkey, draw_banana_tree

screen = None 
def set_screen(s):
    global screen
    screen = s


# ─── SOL ───────────────────────────────────────────────────────────────────────
class Sun:
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.radius = 20
        self.lifetime = 240

    def update(self):
        self.lifetime -= 1

    def draw(self):
        pygame.draw.circle(screen, (255, 200, 0),  (int(self.x), int(self.y)), self.radius + 5)
        pygame.draw.circle(screen, (255, 180, 0),  (int(self.x), int(self.y)), self.radius)
        pygame.draw.circle(screen, YELLOW,          (int(self.x), int(self.y)), self.radius - 3)
        pygame.draw.circle(screen, (255, 240, 150), (int(self.x), int(self.y)), self.radius - 8)
        pygame.draw.circle(screen, (255, 255, 200), (int(self.x - 6), int(self.y - 6)), 5)
        pygame.draw.circle(screen, (255, 200, 0),  (int(self.x), int(self.y)), self.radius, 2)


# ─── Banan träd ────────────────────────────────────────────────────────────────────
class Plant:
    GRID_LEFT = (WIDTH - COLS * GRID_SIZE) // 2
    GRID_TOP  = 100

    def __init__(self, row, col):
        self.row = row
        self.col = col
        self.x = self.GRID_LEFT + col * GRID_SIZE + GRID_SIZE // 2
        self.y = self.GRID_TOP  + row * GRID_SIZE + GRID_SIZE // 2
        self.health = 60
        self.size   = 30

    def draw(self): pass
    def update(self): pass


class Sunflower(Plant):
    def __init__(self, row, col):
        super().__init__(row, col)
        self.sun_timer    = 0
        self.sun_interval = 450
        self.bob          = 0

    def update(self):
        self.bob += 1
        self.sun_timer += 1
        if self.sun_timer >= self.sun_interval:
            self.sun_timer = 0
            return Sun(self.x, self.y)
        return None

    def draw(self):
        draw_banana_tree(screen, self.x, self.y + 10, self.bob)


class Peashooter(Plant):
    def __init__(self, row, col):
        super().__init__(row, col)
        self.shoot_timer    = 0
        self.shoot_interval = 110
        self.aiming         = False

    def update(self, zombies):
        self.shoot_timer += 1
        self.aiming = False
        for z in zombies:
            if z.row == self.row and z.x > self.x:
                self.aiming = True
                if self.shoot_timer >= self.shoot_interval:
                    self.shoot_timer = 0
                    return Pea(self.x, self.y, self.row)
        return None

    def draw(self):
        draw_btd_monkey(screen, self.x, self.y + 8, scale=0.85)


class Repeater(Plant):
    def __init__(self, row, col):
        super().__init__(row, col)
        self.shoot_timer    = 0
        self.shoot_interval = 110
        self.double_shot    = False
        self.aiming         = False

    def update(self, zombies):
        self.shoot_timer += 1
        self.aiming = False
        for z in zombies:
            if z.row == self.row and z.x > self.x:
                self.aiming = True
                if self.shoot_timer >= self.shoot_interval:
                    self.shoot_timer = 0
                    self.double_shot = True
                    return Pea(self.x, self.y, self.row)
                elif self.double_shot and self.shoot_timer >= 10:
                    self.double_shot = False
                    return Pea(self.x, self.y, self.row)
        return None

    def draw(self):
        draw_btd_monkey(screen, self.x, self.y + 8, scale=0.9,
                        headband_color=(200, 30, 30),
                        has_double_bow=True)


class WallNut(Plant):
    def __init__(self, row, col):
        super().__init__(row, col)
        self.health = 400

    def update(self, zombies=None):
        return None

    def draw(self):
        draw_btd_monkey(screen, self.x, self.y + 5, scale=1.05,
                        is_gorilla=True,
                        health_ratio=self.health / 400)


# ─── Projectile ────────────────────────────────────────────────────────────────
class Pea:
    def __init__(self, x, y, row):
        self.x      = x
        self.y      = y
        self.row    = row
        self.speed  = 5
        self.radius = 8
        self.damage = 15
        self.trail  = []

    def update(self):
        self.trail.append((self.x, self.y))
        if len(self.trail) > 5:
            self.trail.pop(0)
        self.x += self.speed

    def draw(self):
        pygame.draw.line(screen, (150, 100, 40),
                         (int(self.x - 14), int(self.y)),
                         (int(self.x + 6),  int(self.y)), 3)
        tip = [(int(self.x+10), int(self.y)),
               (int(self.x+2),  int(self.y-5)),
               (int(self.x+2),  int(self.y+5))]
        pygame.draw.polygon(screen, (160, 160, 180), tip)
        pygame.draw.line(screen, (220, 40, 40),
                         (int(self.x-14), int(self.y)),
                         (int(self.x-20), int(self.y-5)), 2)
        pygame.draw.line(screen, (220, 40, 40),
                         (int(self.x-14), int(self.y)),
                         (int(self.x-20), int(self.y+5)), 2)


# ─── Gräsklippare ──────────────────────────────────────────────────
class BowlingBall:
    def __init__(self, row):
        self.row        = row
        self.x          = (WIDTH - COLS * GRID_SIZE) // 2
        self.y          = 100 + row * GRID_SIZE + GRID_SIZE // 2
        self.speed      = 8
        self.radius     = 30
        self.damage     = 200
        self.rotation   = 0
        self.hit_zombies = []
        self.active     = True

    def update(self):
        if self.active:
            self.x        += self.speed
            self.rotation += 20

    def draw(self):
        if not self.active:
            return
        pygame.draw.rect(screen, (200, 50, 50),
                         (self.x-35, self.y-20, 70, 40), border_radius=8)
        pygame.draw.rect(screen, (180, 40, 40),
                         (self.x-35, self.y-20, 70, 40), 3, border_radius=8)
        pygame.draw.rect(screen, (150, 150, 150), (self.x+25, self.y-15, 15, 30))
        for dx in [-20, 20]:
            pygame.draw.circle(screen, (40, 40, 40), (int(self.x+dx), int(self.y+18)), 12)
            pygame.draw.circle(screen, (60, 60, 60), (int(self.x+dx), int(self.y+18)), 8)
        pygame.draw.rect(screen, (100, 100, 100), (self.x-25, self.y-30, 5, 15))
        pygame.draw.circle(screen, (100, 100, 100), (int(self.x), int(self.y)), 10)
        for i in range(3):
            pygame.draw.line(screen, (200, 200, 200),
                             (self.x-50-i*10, self.y-10+i*10),
                             (self.x-40-i*10, self.y-10+i*10), 2)


# ─── fåglar ────────────────────────────────────────────────────────────────────
class Zombie:
    def __init__(self, row, wave=1, zombie_type="normal"):
        self.row         = row
        self.x           = WIDTH - 50
        self.y           = 100 + row * GRID_SIZE + GRID_SIZE // 2
        self.zombie_type = zombie_type

        if zombie_type == "normal":
            self.health = 60  + (wave-1)*15;  self.speed = 0.4+(wave-1)*0.08
            self.reward = 25  + (wave-1)*5;   self.color = (220, 20, 20)
        elif zombie_type == "fast":
            self.health = 40  + (wave-1)*12;  self.speed = 0.8+(wave-1)*0.12
            self.reward = 30  + (wave-1)*5;   self.color = (220, 200, 180)
        elif zombie_type == "tank":
            self.health = 120 + (wave-1)*30;  self.speed = 0.25+(wave-1)*0.05
            self.reward = 50  + (wave-1)*10;  self.color = (100, 120, 140)

        self.max_health     = self.health
        self.size           = 35
        self.eating         = False
        self.walk_animation = 0

    def update(self):
        if not self.eating:
            self.x -= self.speed
            self.walk_animation += 1

    def draw(self):
        if   self.zombie_type == "fast": self._draw_battle_droid()
        elif self.zombie_type == "tank": self._draw_super_battle_droid()
        else:                            self._draw_lightning_mcqueen()

        if self.health < self.max_health:
            bw = 44; bh = 6
            hp = max(0, self.health / self.max_health)
            bar_y = self.y - 72 if self.zombie_type == "tank" else self.y - 62
            pygame.draw.rect(screen, RED,   (self.x-bw//2, bar_y, bw,    bh))
            pygame.draw.rect(screen, GREEN, (self.x-bw//2, bar_y, bw*hp, bh))
            pygame.draw.rect(screen, BLACK, (self.x-bw//2, bar_y, bw,    bh), 1)

    def _draw_lightning_mcqueen(self):
        x, y = self.x, self.y
        wa   = self.walk_animation

        pygame.draw.ellipse(screen, (30, 80, 30), (x-18, y+29, 36, 8))

        for dx, phase in [(-6, 0), (6, math.pi)]:
            sw  = int(6 * math.sin(wa * 0.22 + phase))
            kx  = x + dx + sw//2
            ky  = y + 22
            fx  = kx + sw//3
            fy  = ky + 11
            pygame.draw.line(screen, (230, 90, 10),  (x+dx, y+16), (kx, ky), 4)
            pygame.draw.line(screen, (200, 70, 0),   (kx, ky),     (fx, fy), 3)
            for ang, ln in [(-38, 9), (0, 11), (38, 9)]:
                pygame.draw.line(screen, (190, 60, 0),
                    (fx, fy),
                    (fx+int(ln*math.sin(math.radians(ang))),
                     fy+int(ln*math.cos(math.radians(ang)))), 2)

        tb = (x-17, y+4)
        for i, ang in enumerate([-42, -22, -4, 16, 34]):
            r  = math.radians(180+ang)
            tx = tb[0]+int(20*math.cos(r))
            ty = tb[1]+int(20*math.sin(r))
            dark = max(120, 140+i*10)
            pygame.draw.line(screen, (dark, 0, 0),              tb, (tx, ty), 5)
            pygame.draw.line(screen, (min(255, dark+60), 20, 20), tb, (tx, ty), 2)

        flap = int(4*math.sin(wa*0.18)) if not self.eating else 0
        for sign, dark, mid in [(-1, (145,5,5), (175,12,12)), (1, (185,10,10), (215,30,30))]:
            pts = [
                (x+sign*12, y+1),
                (x+sign*32, y-2-flap),
                (x+sign*34, y+10-flap//2),
                (x+sign*26, y+20),
                (x+sign*12, y+18),
            ]
            pygame.draw.polygon(screen, dark, pts)
            pygame.draw.polygon(screen, mid,  pts, 2)
            for fi in range(3):
                wx = x + sign*(16+fi*7)
                pygame.draw.line(screen, (100, 0, 0),
                    (wx, y+16), (wx+sign*(6+fi*2), y+6-flap//2), 2)

        pygame.draw.ellipse(screen, (180, 10, 10),  (x-21, y-9,  42, 38))
        pygame.draw.ellipse(screen, (215, 30, 30),  (x-19, y-7,  38, 34))
        pygame.draw.ellipse(screen, (240, 65, 65),  (x-13, y-5,  16,  9))
        pygame.draw.ellipse(screen, (255, 105, 0),  (x-13, y+5,  26, 24))
        pygame.draw.ellipse(screen, (255, 145, 20), (x-10, y+8,  20, 18))
        pygame.draw.ellipse(screen, (255, 190, 70), (x-5,  y+12, 10, 10))

        hx, hy = x+8, y-21
        pygame.draw.circle(screen, (180, 10, 10),  (hx, hy), 17)
        pygame.draw.circle(screen, (218, 30, 30),  (hx, hy), 15)
        pygame.draw.ellipse(screen, (240, 60, 60), (hx-8, hy-10, 10, 7))
        pygame.draw.ellipse(screen, (255, 115, 0), (hx-7, hy-5, 16, 12))

        for cdx, cdy in [(-4, -14), (0, -16), (4, -13)]:
            pygame.draw.polygon(screen, (150, 0, 0), [
                (hx+cdx-2, hy+cdy+7), (hx+cdx+2, hy+cdy+7), (hx+cdx, hy+cdy)])
            pygame.draw.polygon(screen, (200, 20, 20), [
                (hx+cdx-1, hy+cdy+6), (hx+cdx+1, hy+cdy+6), (hx+cdx, hy+cdy+1)])

        ex_, ey_ = hx+7, hy-3
        pygame.draw.circle(screen, (15, 8, 0),    (ex_,   ey_),   7)
        pygame.draw.circle(screen, WHITE,          (ex_,   ey_),   6)
        pygame.draw.circle(screen, (30, 145, 30),  (ex_+1, ey_+1), 4)
        pygame.draw.circle(screen, (10, 60, 10),   (ex_+1, ey_+1), 2)
        pygame.draw.circle(screen, WHITE,          (ex_-2, ey_-2), 2)
        pygame.draw.line(screen, (100, 0, 0), (ex_-4, ey_-7), (ex_+4, ey_-5), 2)

        if not self.eating:
            pygame.draw.polygon(screen, (255, 175, 0), [(hx+16, hy-2), (hx+8, hy-6), (hx+8, hy-1)])
            pygame.draw.polygon(screen, (220, 130, 0), [(hx+16, hy-2), (hx+8, hy-1), (hx+8, hy+4)])
            pygame.draw.line(screen, (255, 210, 60), (hx+9, hy-3), (hx+14, hy-3), 1)
        else:
            pygame.draw.polygon(screen, (255, 175, 0), [(hx+17, hy-3), (hx+8, hy-8), (hx+8, hy-2)])
            pygame.draw.polygon(screen, (220, 130, 0), [(hx+17, hy-3), (hx+8, hy-2), (hx+8, hy+6)])
            pygame.draw.ellipse(screen, (160, 20, 20), (hx+9, hy-2, 6, 6))

    def _draw_battle_droid(self):
        x, y = self.x, self.y
        wa   = self.walk_animation

        pygame.draw.ellipse(screen, (30, 80, 30), (x-12, y+31, 24, 7))

        flap = int(6*math.sin(wa*0.26))
        for fork_dy, spread in [(-9, -10), (9, 10)]:
            pts = [
                (x-14, y+4),
                (x-30, y+5+fork_dy//2+flap//4),
                (x-44, y+fork_dy+spread+flap//2),
            ]
            for j in range(len(pts)-1):
                pygame.draw.line(screen, (15, 40, 150),   pts[j], pts[j+1], 5)
                pygame.draw.line(screen, (70, 120, 220),  pts[j], pts[j+1], 3)
                pygame.draw.line(screen, (140, 190, 255), pts[j], pts[j+1], 1)
        for tsy in [-8, 8]:
            pygame.draw.circle(screen, WHITE, (x-42, y+4+tsy), 3)

        flap2 = int(7*math.sin(wa*0.26))
        for sign in [-1, 1]:
            pts = [
                (x+sign*5,  y-1),
                (x+sign*34, y-14-flap2),
                (x+sign*38, y-2-flap2//2),
                (x+sign*28, y+9),
                (x+sign*6,  y+8),
            ]
            pygame.draw.polygon(screen, (20, 58, 168), pts)
            pygame.draw.polygon(screen, (12, 38, 120), pts, 2)
            sheen = [pts[0], pts[1],
                     (x+sign*30, y-10-flap2),
                     (x+sign*8, y+2)]
            pygame.draw.polygon(screen, (70, 110, 210), sheen)
            pygame.draw.line(screen, (130, 180, 255),
                pts[0], (x+sign*32, y-12-flap2), 2)
            for fi in range(4):
                p1x = x + sign*(10+fi*7)
                p1y = y + 6
                p2x = x + sign*(16+fi*6)
                p2y = y - 6 - flap2//2
                pygame.draw.line(screen, (12, 38, 120), (p1x, p1y), (p2x, p2y), 1)

        body = [(x-14,y+7),(x-2,y-9),(x+19,y-4),(x+17,y+11),(x-2,y+15)]
        pygame.draw.polygon(screen, (22, 72, 185), body)
        pygame.draw.polygon(screen, (12, 48, 140), body, 2)
        belly = [(x-6,y+5),(x+15,y+1),(x+13,y+11),(x-4,y+14)]
        pygame.draw.polygon(screen, (235, 242, 255), belly)
        pygame.draw.ellipse(screen, (195, 100, 30), (x+2,  y-5, 14, 11))
        pygame.draw.ellipse(screen, (230, 140, 55), (x+4,  y-3,  9,  7))

        hx, hy = x+17, y-8
        pygame.draw.circle(screen, (18, 60, 170), (hx, hy), 14)
        pygame.draw.circle(screen, (45, 95, 215), (hx, hy), 12)
        pygame.draw.ellipse(screen, (80, 140, 240), (hx-6, hy-8, 9, 6))
        pygame.draw.ellipse(screen, (185, 95, 25),  (hx-5, hy-5, 13, 9))

        ex_, ey_ = hx+5, hy-1
        pygame.draw.circle(screen, BLACK,       (ex_,   ey_),   6)
        pygame.draw.circle(screen, WHITE,       (ex_,   ey_),   5)
        pygame.draw.circle(screen, (0, 0, 100), (ex_+1, ey_+1), 3)
        pygame.draw.circle(screen, BLACK,       (ex_+1, ey_+1), 2)
        pygame.draw.circle(screen, WHITE,       (ex_-1, ey_-2), 2)

        if not self.eating:
            pygame.draw.polygon(screen, (255, 215, 0), [(hx+14, hy),   (hx+7, hy-4), (hx+7, hy)])
            pygame.draw.polygon(screen, (215, 160, 0), [(hx+14, hy),   (hx+7, hy),   (hx+7, hy+4)])
        else:
            pygame.draw.polygon(screen, (255, 215, 0), [(hx+16, hy-1), (hx+7, hy-6), (hx+7, hy-1)])
            pygame.draw.polygon(screen, (215, 160, 0), [(hx+16, hy-1), (hx+7, hy-1), (hx+7, hy+6)])

    def _draw_super_battle_droid(self):
        x, y = self.x, self.y
        wa   = self.walk_animation

        pygame.draw.ellipse(screen, (20, 65, 20), (x-32, y+36, 64, 14))

        for dx, phase in [(-11, 0), (11, math.pi)]:
            stomp = int(4*math.sin(wa*0.11+phase))
            kx, ky = x+dx+stomp//2, y+25
            fx, fy = kx, ky+17+stomp//2
            pygame.draw.line(screen, (75, 50, 12),  (x+dx, y+16), (kx, ky), 10)
            pygame.draw.line(screen, (100, 70, 20), (x+dx+1, y+17), (kx+1, ky), 7)
            pygame.draw.line(screen, (105, 72, 18), (kx, ky), (fx, fy), 8)
            pygame.draw.line(screen, (130, 92, 30), (kx+1, ky), (fx+1, fy), 5)
            for si in range(4):
                sy2 = ky+4+si*5
                pygame.draw.circle(screen, (85, 58, 10), (kx, sy2), 3)
            for ang, tl in [(-42, 15), (-5, 17), (32, 15)]:
                tex = fx+int(tl*math.sin(math.radians(ang)))
                tey = fy+int(tl*math.cos(math.radians(ang)))
                pygame.draw.line(screen, (65, 42, 4),  (fx, fy), (tex, tey), 5)
                pygame.draw.line(screen, (90, 65, 15), (fx, fy), (tex, tey), 2)

        flap = int(5*math.sin(wa*0.08))
        for sign in [-1, 1]:
            w = [
                (x+sign*12, y-5),
                (x+sign*42, y-20-flap),
                (x+sign*50, y-5-flap//2),
                (x+sign*46, y+14),
                (x+sign*30, y+22),
                (x+sign*12, y+17),
            ]
            pygame.draw.polygon(screen, (35, 28, 22), w)
            pygame.draw.polygon(screen, (18, 13,  9), w, 2)
            cov = [
                (x+sign*14, y-3),
                (x+sign*40, y-18-flap),
                (x+sign*42, y-10-flap//2),
                (x+sign*18, y+5),
            ]
            pygame.draw.polygon(screen, (72, 60, 48), cov)
            tip_x = x+sign*48
            tip_y = y-4-flap//2
            for fi in range(7):
                ang = math.radians(75+fi*13)*sign
                pfx = tip_x+int(22*math.cos(ang))
                pfy = tip_y+int(22*math.sin(ang))
                pygame.draw.line(screen, (28, 20, 14), (tip_x, tip_y), (pfx, pfy), 5)
                pygame.draw.line(screen, (55, 44, 32), (tip_x, tip_y), (pfx, pfy), 2)
            pygame.draw.line(screen, (210, 205, 195),
                (x+sign*14, y+15), (x+sign*42, y+9), 4)

        pygame.draw.ellipse(screen, (32, 25, 18), (x-26, y-13, 52, 44))
        pygame.draw.ellipse(screen, (50, 40, 30), (x-22, y-9,  44, 36))
        pygame.draw.ellipse(screen, (225, 220, 210), (x-18, y-23, 36, 22))
        pygame.draw.ellipse(screen, (245, 242, 238), (x-13, y-21, 26, 16))
        for ri in range(6):
            ra = math.radians(-60+ri*24)
            pygame.draw.ellipse(screen, (240, 238, 232),
                (x+int(10*math.cos(ra))-5, y-22+int(6*math.sin(ra))-4, 10, 8))

        for ni in range(6):
            ny2 = y-25-ni*6
            w2  = max(4, 15-ni*2)
            pygame.draw.ellipse(screen, (165, 52, 40), (x-w2//2, ny2, w2, 8))
            pygame.draw.ellipse(screen, (200, 82, 62), (x-w2//2+1, ny2+1, max(2, w2-2), 5))

        hx, hy = x+3, y-53
        pygame.draw.circle(screen, (165, 50, 38), (hx, hy), 21)
        pygame.draw.circle(screen, (198, 75, 60), (hx, hy), 19)
        for bi in range(5):
            ba = math.radians(bi*72+8)
            pygame.draw.circle(screen, (182, 62, 48),
                (hx+int(9*math.cos(ba)), hy+int(9*math.sin(ba))), 4)
        for fi in range(6):
            fa = math.radians(125+fi*13)
            pygame.draw.line(screen, (28, 20, 14),
                (hx+int(15*math.cos(fa)), hy+int(15*math.sin(fa))),
                (hx+int(24*math.cos(fa)), hy+int(24*math.sin(fa))), 3)

        pygame.draw.line(screen, (90, 25, 15),  (hx-14, hy-13), (hx-2, hy-8), 5)
        pygame.draw.line(screen, (90, 25, 15),  (hx+2,  hy-8),  (hx+14, hy-13), 5)
        pygame.draw.line(screen, (210, 95, 75), (hx-13, hy-12), (hx-3, hy-8), 2)
        pygame.draw.line(screen, (210, 95, 75), (hx+3,  hy-8),  (hx+13, hy-12), 2)

        for ex_off in [-7, 7]:
            ex_, ey_ = hx+ex_off, hy-3
            pygame.draw.circle(screen, (15, 8, 4),   (ex_,   ey_),   9)
            pygame.draw.circle(screen, WHITE,         (ex_,   ey_),   8)
            pygame.draw.circle(screen, (205, 180, 0), (ex_+1, ey_+1), 6)
            pygame.draw.circle(screen, (130, 105, 0), (ex_+1, ey_+1), 4)
            pygame.draw.circle(screen, BLACK,         (ex_+1, ey_+1), 2)
            pygame.draw.circle(screen, WHITE,         (ex_-2, ey_-3), 2)
            pygame.draw.arc(screen, (130, 42, 28),
                (ex_-8, ey_-13, 16, 11), 0.3, math.pi-0.3, 3)

        upper = [
            (hx-3,  hy+7),
            (hx+22, hy+1),
            (hx+20, hy+10),
            (hx+13, hy+17),
            (hx-1,  hy+15),
        ]
        pygame.draw.polygon(screen, (195, 170, 0), upper)
        pygame.draw.polygon(screen, (145, 120, 0), upper, 2)
        pygame.draw.line(screen, (240, 210, 20), (hx, hy+9), (hx+17, hy+5), 2)
        lower = [(hx-1, hy+15), (hx+17, hy+13), (hx+13, hy+19), (hx+2, hy+20)]
        pygame.draw.polygon(screen, (175, 145, 0), lower)
        pygame.draw.polygon(screen, (125, 100, 0), lower, 2)
        pygame.draw.ellipse(screen, (135, 105, 0), (hx+8, hy+3, 9, 5))
        pygame.draw.ellipse(screen, (185, 65, 50), (hx-4, hy+13, 15, 11))
        pygame.draw.ellipse(screen, (212, 90, 70), (hx-2, hy+14, 11,  8))
