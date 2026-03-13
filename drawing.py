# author Kevin Andreic
# author Benjamin Wall Freyne
# __version__ = "1.0.0"
#__email__   = "kevin.andreic@elev.ga.dbgy.se"
# __email__  = "benjamin.wallfreyne@elev.ga.dbgy.se"

import pygame
import math
from constants import (
    M_BODY, M_BODY_DARK, M_FACE, M_EYE_W, M_OUTLINE,
    WHITE, BLACK, YELLOW
)

def draw_btd_monkey(screen, cx, cy, scale=1.0,
                    headband_color=None, has_double_bow=False,
                    is_gorilla=False, health_ratio=1.0):
    s = scale

    if is_gorilla:
        _draw_gorilla(screen, cx, cy, s, health_ratio)
        return

    pygame.draw.ellipse(screen, (20, 20, 20),
                        (int(cx - 22*s), int(cy + 32*s), int(44*s), int(10*s)))

    tail_pts = []
    for t in range(12):
        a = math.radians(t * 15)
        tx = cx + 18*s + 14*s * math.sin(a)
        ty = cy + 22*s - 10*s * math.cos(a) + t * 1.5*s
        tail_pts.append((int(tx), int(ty)))
    if len(tail_pts) > 1:
        pygame.draw.lines(screen, M_BODY_DARK, False, tail_pts, max(1, int(5*s)))
        pygame.draw.lines(screen, M_BODY, False, tail_pts, max(1, int(3*s)))

    pygame.draw.line(screen, M_OUTLINE,
                     (int(cx - 8*s), int(cy + 22*s)),
                     (int(cx - 13*s), int(cy + 38*s)), max(1, int(8*s)))
    pygame.draw.line(screen, M_BODY,
                     (int(cx - 8*s), int(cy + 22*s)),
                     (int(cx - 13*s), int(cy + 38*s)), max(1, int(6*s)))
    pygame.draw.ellipse(screen, M_BODY_DARK,
                        (int(cx - 20*s), int(cy + 35*s), int(14*s), int(8*s)))
    pygame.draw.line(screen, M_OUTLINE,
                     (int(cx + 8*s), int(cy + 22*s)),
                     (int(cx + 14*s), int(cy + 38*s)), max(1, int(8*s)))
    pygame.draw.line(screen, M_BODY,
                     (int(cx + 8*s), int(cy + 22*s)),
                     (int(cx + 14*s), int(cy + 38*s)), max(1, int(6*s)))
    pygame.draw.ellipse(screen, M_BODY_DARK,
                        (int(cx + 8*s), int(cy + 35*s), int(14*s), int(8*s)))

    body_rect = (int(cx - 16*s), int(cy - 5*s), int(32*s), int(30*s))
    pygame.draw.ellipse(screen, M_OUTLINE, body_rect)
    body_inner = (int(cx - 14*s), int(cy - 3*s), int(28*s), int(26*s))
    pygame.draw.ellipse(screen, M_BODY, body_inner)
    belly = (int(cx - 8*s), int(cy + 2*s), int(16*s), int(16*s))
    pygame.draw.ellipse(screen, M_FACE, belly)

    pygame.draw.line(screen, M_OUTLINE,
                     (int(cx - 14*s), int(cy)),
                     (int(cx - 30*s), int(cy + 14*s)), max(1, int(8*s)))
    pygame.draw.line(screen, M_BODY,
                     (int(cx - 14*s), int(cy)),
                     (int(cx - 30*s), int(cy + 14*s)), max(1, int(6*s)))
    pygame.draw.circle(screen, M_BODY_DARK,
                       (int(cx - 30*s), int(cy + 14*s)), max(1, int(5*s)))

    pygame.draw.line(screen, M_OUTLINE,
                     (int(cx + 14*s), int(cy)),
                     (int(cx + 32*s), int(cy + 6*s)), max(1, int(8*s)))
    pygame.draw.line(screen, M_BODY,
                     (int(cx + 14*s), int(cy)),
                     (int(cx + 32*s), int(cy + 6*s)), max(1, int(6*s)))
    pygame.draw.circle(screen, M_BODY_DARK,
                       (int(cx + 32*s), int(cy + 6*s)), max(1, int(5*s)))

    head_r = int(20*s)
    pygame.draw.circle(screen, M_OUTLINE, (int(cx), int(cy - 16*s)), head_r + 2)
    pygame.draw.circle(screen, M_BODY,    (int(cx), int(cy - 16*s)), head_r)

    pygame.draw.circle(screen, M_OUTLINE, (int(cx - 18*s), int(cy - 16*s)), int(7*s))
    pygame.draw.circle(screen, M_BODY,    (int(cx - 18*s), int(cy - 16*s)), int(6*s))
    pygame.draw.circle(screen, M_FACE,    (int(cx - 18*s), int(cy - 16*s)), int(4*s))
    pygame.draw.circle(screen, M_OUTLINE, (int(cx + 18*s), int(cy - 16*s)), int(7*s))
    pygame.draw.circle(screen, M_BODY,    (int(cx + 18*s), int(cy - 16*s)), int(6*s))
    pygame.draw.circle(screen, M_FACE,    (int(cx + 18*s), int(cy - 16*s)), int(4*s))

    pygame.draw.ellipse(screen, M_FACE,
                        (int(cx - 12*s), int(cy - 10*s), int(24*s), int(18*s)))

    for hx, hy, ha in [(-8, -32, -0.4), (0, -35, 0), (8, -32, 0.4)]:
        pygame.draw.polygon(screen, M_BODY_DARK, [
            (int(cx + hx*s), int(cy + hy*s)),
            (int(cx + (hx-4)*s), int(cy + (hy+9)*s)),
            (int(cx + (hx+4)*s), int(cy + (hy+9)*s)),
        ])
        pygame.draw.polygon(screen, M_BODY, [
            (int(cx + hx*s), int(cy + hy*s) + 2),
            (int(cx + (hx-3)*s), int(cy + (hy+8)*s)),
            (int(cx + (hx+3)*s), int(cy + (hy+8)*s)),
        ])

    eye_size = int(9*s)
    pygame.draw.circle(screen, M_OUTLINE,
                       (int(cx - 7*s), int(cy - 18*s)), eye_size + 1)
    pygame.draw.circle(screen, M_EYE_W,
                       (int(cx - 7*s), int(cy - 18*s)), eye_size)
    pygame.draw.circle(screen, (80, 50, 10),
                       (int(cx - 6*s), int(cy - 18*s)), int(5*s))
    pygame.draw.circle(screen, BLACK,
                       (int(cx - 6*s), int(cy - 18*s)), int(3*s))
    pygame.draw.circle(screen, WHITE,
                       (int(cx - 8*s), int(cy - 20*s)), int(2*s))
    pygame.draw.circle(screen, M_OUTLINE,
                       (int(cx + 7*s), int(cy - 18*s)), eye_size + 1)
    pygame.draw.circle(screen, M_EYE_W,
                       (int(cx + 7*s), int(cy - 18*s)), eye_size)
    pygame.draw.circle(screen, (80, 50, 10),
                       (int(cx + 8*s), int(cy - 18*s)), int(5*s))
    pygame.draw.circle(screen, BLACK,
                       (int(cx + 8*s), int(cy - 18*s)), int(3*s))
    pygame.draw.circle(screen, WHITE,
                       (int(cx + 6*s), int(cy - 20*s)), int(2*s))

    pygame.draw.circle(screen, M_OUTLINE,
                       (int(cx - 3*s), int(cy - 10*s)), int(2*s))
    pygame.draw.circle(screen, M_OUTLINE,
                       (int(cx + 3*s), int(cy - 10*s)), int(2*s))

    pygame.draw.arc(screen, M_OUTLINE,
                    (int(cx - 7*s), int(cy - 7*s), int(14*s), int(8*s)),
                    math.pi, 0, max(1, int(2*s)))

    if headband_color:
        pygame.draw.arc(screen, headband_color,
                        (int(cx - 20*s), int(cy - 28*s), int(40*s), int(18*s)),
                        0, math.pi, max(1, int(5*s)))
        pygame.draw.arc(screen, tuple(max(0, c-40) for c in headband_color),
                        (int(cx - 20*s), int(cy - 28*s), int(40*s), int(18*s)),
                        0, math.pi, max(1, int(2*s)))

    bx = int(cx - 30*s)
    by = int(cy + 14*s)
    pygame.draw.arc(screen, M_BODY_DARK,
                    (bx - int(6*s), by - int(14*s), int(12*s), int(28*s)),
                    -0.9, 0.9, max(1, int(4*s)))
    pygame.draw.line(screen, (200, 200, 200),
                     (bx + int(5*s), by - int(12*s)),
                     (bx + int(5*s), by + int(12*s)), max(1, int(1*s)))

    if has_double_bow:
        bx2 = int(cx - 26*s)
        by2 = int(cy + 8*s)
        pygame.draw.arc(screen, (60, 30, 5),
                        (bx2 - int(5*s), by2 - int(10*s), int(10*s), int(20*s)),
                        -0.9, 0.9, max(1, int(3*s)))
        pygame.draw.line(screen, (180, 180, 180),
                         (bx2 + int(4*s), by2 - int(9*s)),
                         (bx2 + int(4*s), by2 + int(9*s)), max(1, int(1*s)))

    ax = int(cx + 32*s)
    ay = int(cy + 6*s)
    pygame.draw.line(screen, (150, 100, 40),
                     (ax - int(18*s), ay),
                     (ax + int(8*s), ay), max(1, int(3*s)))
    tip = [(ax + int(8*s), ay),
           (ax + int(2*s), ay - int(4*s)),
           (ax + int(2*s), ay + int(4*s))]
    pygame.draw.polygon(screen, (160, 160, 180), tip)
    pygame.draw.line(screen, (220, 50, 50),
                     (ax - int(18*s), ay),
                     (ax - int(24*s), ay - int(5*s)), max(1, int(2*s)))
    pygame.draw.line(screen, (220, 50, 50),
                     (ax - int(18*s), ay),
                     (ax - int(24*s), ay + int(5*s)), max(1, int(2*s)))

def _draw_gorilla(screen, cx, cy, s, health_ratio):
    GC   = (45, 28, 8)
    GCL  = (75, 48, 16)
    GCH  = (100, 65, 25)
    GF   = (130, 85, 35)
    GFHI = (160, 110, 55)

    pygame.draw.ellipse(screen, (15, 15, 15),
        (int(cx-34*s), int(cy+40*s), int(68*s), int(14*s)))

    for dx in [-12, 12]:
        pygame.draw.ellipse(screen, GC,
            (int(cx+dx*s-9*s), int(cy+20*s), int(18*s), int(26*s)))
        pygame.draw.ellipse(screen, GCL,
            (int(cx+dx*s-6*s), int(cy+22*s), int(12*s), int(18*s)))
        pygame.draw.ellipse(screen, GC,
            (int(cx+dx*s-11*s), int(cy+40*s), int(22*s), int(10*s)))
        for t in range(3):
            pygame.draw.circle(screen, GCH,
                (int(cx+dx*s-6*s+t*6*s), int(cy+44*s)), max(1, int(3*s)))

    pygame.draw.ellipse(screen, GC,
        (int(cx-28*s), int(cy-14*s), int(56*s), int(50*s)))
    pygame.draw.ellipse(screen, GCL,
        (int(cx-24*s), int(cy-10*s), int(48*s), int(42*s)))
    pygame.draw.ellipse(screen, (130, 100, 55),
        (int(cx-16*s), int(cy-14*s), int(32*s), int(20*s)))
    pygame.draw.ellipse(screen, (160, 130, 80),
        (int(cx-12*s), int(cy-12*s), int(24*s), int(14*s)))
    pygame.draw.ellipse(screen, GF,
        (int(cx-12*s), int(cy+4*s), int(24*s), int(22*s)))
    pygame.draw.ellipse(screen, GFHI,
        (int(cx-8*s), int(cy+7*s), int(16*s), int(14*s)))

    for sign in [-1, 1]:
        pygame.draw.ellipse(screen, GC,
            (int(cx + sign*16*s), int(cy-12*s), int(sign*30*s if sign==1 else 30*s), int(16*s)))
        pygame.draw.ellipse(screen, GCL,
            (int(cx + sign*18*s), int(cy-10*s), int(sign*24*s if sign==1 else 24*s), int(12*s)))
        fax = int(cx + sign*46*s)
        fay = int(cy + 8*s)
        pygame.draw.ellipse(screen, GC,
            (int(fax - 11*s), int(fay - 8*s), int(22*s), int(22*s)))
        pygame.draw.ellipse(screen, GCL,
            (int(fax - 8*s), int(fay - 5*s), int(16*s), int(16*s)))
        for k in range(4):
            pygame.draw.circle(screen, GCH,
                (int(fax + sign*(k-1.5)*3*s), int(fay - 6*s)), max(1, int(3*s)))
        pygame.draw.circle(screen, GC,
            (int(fax), int(fay)), max(1, int(2*s)))

    pygame.draw.rect(screen, GC,
        (int(cx-10*s), int(cy-18*s), int(20*s), int(10*s)), border_radius=4)
    pygame.draw.rect(screen, GCL,
        (int(cx-7*s), int(cy-17*s), int(14*s), int(8*s)), border_radius=3)

    pygame.draw.polygon(screen, GC, [
        (int(cx-6*s), int(cy-44*s)),
        (int(cx+6*s), int(cy-44*s)),
        (int(cx+10*s), int(cy-30*s)),
        (int(cx-10*s), int(cy-30*s)),
    ])
    pygame.draw.circle(screen, GC,  (int(cx), int(cy-32*s)), int(22*s))
    pygame.draw.circle(screen, GCL, (int(cx), int(cy-32*s)), int(20*s))
    pygame.draw.ellipse(screen, GC,
        (int(cx-20*s), int(cy-44*s), int(40*s), int(16*s)))
    pygame.draw.ellipse(screen, GCL,
        (int(cx-17*s), int(cy-42*s), int(34*s), int(10*s)))

    for ex in [-20, 20]:
        pygame.draw.circle(screen, GC,  (int(cx+ex*s), int(cy-30*s)), int(8*s))
        pygame.draw.circle(screen, GCL, (int(cx+ex*s), int(cy-30*s)), int(6*s))
        pygame.draw.circle(screen, GF,  (int(cx+ex*s), int(cy-30*s)), int(4*s))

    pygame.draw.ellipse(screen, GF,
        (int(cx-14*s), int(cy-24*s), int(28*s), int(22*s)))
    pygame.draw.ellipse(screen, GFHI,
        (int(cx-10*s), int(cy-21*s), int(20*s), int(15*s)))

    pygame.draw.line(screen, (20, 10, 2),
        (int(cx-20*s), int(cy-44*s)), (int(cx-5*s), int(cy-38*s)), max(1, int(4*s)))
    pygame.draw.line(screen, (20, 10, 2),
        (int(cx+5*s),  int(cy-38*s)), (int(cx+20*s), int(cy-44*s)), max(1, int(4*s)))
    pygame.draw.line(screen, GCL,
        (int(cx-18*s), int(cy-43*s)), (int(cx-6*s), int(cy-37*s)), max(1, int(2*s)))
    pygame.draw.line(screen, GCL,
        (int(cx+6*s), int(cy-37*s)), (int(cx+18*s), int(cy-43*s)), max(1, int(2*s)))

    for ex in [-8, 8]:
        pygame.draw.circle(screen, (20, 10, 2),
            (int(cx+ex*s), int(cy-36*s)), int(8*s)+2)
        pygame.draw.circle(screen, WHITE,
            (int(cx+ex*s), int(cy-36*s)), int(8*s))
        pygame.draw.circle(screen, (200, 20, 20),
            (int(cx+ex*s+1*s), int(cy-36*s)), int(5*s))
        pygame.draw.circle(screen, BLACK,
            (int(cx+ex*s+1*s), int(cy-36*s)), int(3*s))
        pygame.draw.circle(screen, WHITE,
            (int(cx+ex*s-2*s), int(cy-39*s)), int(2*s))

    pygame.draw.ellipse(screen, GC,
        (int(cx-8*s), int(cy-22*s), int(16*s), int(10*s)))
    pygame.draw.circle(screen, (30, 15, 4), (int(cx-4*s), int(cy-19*s)), int(3*s))
    pygame.draw.circle(screen, (30, 15, 4), (int(cx+4*s), int(cy-19*s)), int(3*s))

    pygame.draw.ellipse(screen, (20, 10, 2),
        (int(cx-12*s), int(cy-10*s), int(24*s), int(14*s)))
    pygame.draw.ellipse(screen, (80, 20, 20),
        (int(cx-10*s), int(cy-9*s), int(20*s), int(10*s)))
    for i in range(4):
        pygame.draw.rect(screen, WHITE,
            (int(cx-9*s + i*6*s), int(cy-9*s), int(5*s), int(6*s)),
            border_radius=1)
    for fx in [-10, 8]:
        pygame.draw.polygon(screen, WHITE, [
            (int(cx+fx*s),     int(cy-9*s)),
            (int(cx+fx*s+4*s), int(cy-9*s)),
            (int(cx+fx*s+2*s), int(cy-3*s)),
        ])

    if health_ratio < 0.66:
        pygame.draw.line(screen, (20, 8, 2),
            (int(cx+4*s), int(cy-8*s)), (int(cx+14*s), int(cy+6*s)), max(1, int(2*s)))
    if health_ratio < 0.33:
        pygame.draw.line(screen, (20, 8, 2),
            (int(cx-10*s), int(cy+2*s)), (int(cx-2*s), int(cy+16*s)), max(1, int(2*s)))
        pygame.draw.line(screen, (20, 8, 2),
            (int(cx-6*s), int(cy-20*s)), (int(cx+2*s), int(cy-10*s)), max(1, int(2*s)))
        for bx, by in [(cx+10*s, cy+8*s), (cx-4*s, cy+18*s)]:
            pygame.draw.circle(screen, (180, 0, 0), (int(bx), int(by)), max(1, int(3*s)))

def draw_banana_tree(screen, cx, cy, bob=0):
    by = cy + int(3 * math.sin(bob * 0.2))

    trunk_pts = [
        (cx - 6, by + 30),
        (cx + 6, by + 30),
        (cx + 4, by - 10),
        (cx - 4, by - 10),
    ]
    pygame.draw.polygon(screen, (120, 80, 30), trunk_pts)
    pygame.draw.polygon(screen, (100, 60, 15), trunk_pts, 2)
    for stripe_y in range(by - 5, by + 28, 8):
        pygame.draw.line(screen, (100, 60, 15),
                         (cx - 5, stripe_y), (cx + 5, stripe_y), 1)

    leaf_data = [
        (-30, -30, -0.3), (30, -28, 0.3),
        (-20, -38, -0.6), (20, -36, 0.6),
        (0,   -42,  0.0),
    ]
    for lx, ly, curve in leaf_data:
        sway = int(2 * math.sin(bob * 0.15 + curve))
        base = (cx + sway, by - 10)
        tip  = (cx + lx + sway, by + ly)
        mid  = ((base[0]+tip[0])//2 + int(curve*18), (base[1]+tip[1])//2 - 8)
        for t_n in range(8):
            t  = t_n / 7
            t1 = 1 - t
            px = int(t1*t1*base[0] + 2*t1*t*mid[0] + t*t*tip[0])
            py = int(t1*t1*base[1] + 2*t1*t*mid[1] + t*t*tip[1])
            t2  = (t_n+1) / 7
            t12 = 1 - t2
            px2 = int(t12*t12*base[0] + 2*t12*t2*mid[0] + t2*t2*tip[0])
            py2 = int(t12*t12*base[1] + 2*t12*t2*mid[1] + t2*t2*tip[1])
            pygame.draw.line(screen, (34, 130, 34), (px, py), (px2, py2), 4)
            pygame.draw.line(screen, (60, 170, 60), (px, py), (px2, py2), 2)

    for bx_off, by_off in [(-10, -5), (0, -8), (10, -5), (-5, 2), (5, 2)]:
        bana_x = cx + bx_off
        bana_y = by - 16 + by_off
        pygame.draw.arc(screen, (255, 220, 0),
                        (bana_x - 7, bana_y - 5, 14, 10),
                        0, math.pi, 4)
        pygame.draw.arc(screen, (200, 170, 0),
                        (bana_x - 6, bana_y - 4, 12, 8),
                        0, math.pi, 2)
