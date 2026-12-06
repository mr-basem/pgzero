"""
make_assets.py
--------------
سكريبت بيعمل كل الصور (images) والأصوات (sounds) اللي محتاجينها
في السيشنات من 7 لـ 12.

شغّله مرة واحدة بس من فولدر الكورس:
    python make_assets.py

وهو هيحط الصور والأصوات جوه فولدر كل سيشن.
(ممكن الطلبة بعد كده يرسموا صورهم بنفسهم ويحطوها مكانها بنفس الاسم!)
"""

import math
import os
import random
import struct
import wave

os.environ.setdefault("PYGAME_HIDE_SUPPORT_PROMPT", "1")
import pygame  # noqa: E402

BASE = os.path.dirname(os.path.abspath(__file__))


# ------------------------------------------------------------
# أدوات مساعدة
# ------------------------------------------------------------
def new_surface(w, h):
    return pygame.Surface((w, h), pygame.SRCALPHA)


def save_image(session, name, surf):
    folder = os.path.join(BASE, session, "images")
    os.makedirs(folder, exist_ok=True)
    pygame.image.save(surf, os.path.join(folder, name + ".png"))


def save_sound(session, name, samples, rate=22050):
    folder = os.path.join(BASE, session, "sounds")
    os.makedirs(folder, exist_ok=True)
    path = os.path.join(folder, name + ".wav")
    with wave.open(path, "wb") as f:
        f.setnchannels(1)
        f.setsampwidth(2)
        f.setframerate(rate)
        data = b"".join(
            struct.pack("<h", int(max(-1.0, min(1.0, s)) * 30000)) for s in samples
        )
        f.writeframes(data)


# ------------------------------------------------------------
# الأصوات
# ------------------------------------------------------------
RATE = 22050


def tone_sweep(f1, f2, dur, volume=0.5, square=False):
    n = int(RATE * dur)
    out = []
    phase = 0.0
    for i in range(n):
        t = i / n
        f = f1 + (f2 - f1) * t
        phase += 2 * math.pi * f / RATE
        s = math.sin(phase)
        if square:
            s = 1.0 if s > 0 else -1.0
        env = (1 - t) ** 1.5
        out.append(s * volume * env)
    return out


def noise(dur, volume=0.6, decay=3.0):
    n = int(RATE * dur)
    rnd = random.Random(7)
    out = []
    last = 0.0
    for i in range(n):
        t = i / n
        last = last * 0.6 + rnd.uniform(-1, 1) * 0.4  # نويز ناعم شوية
        out.append(last * volume * (1 - t) ** decay)
    return out


def notes(freqs, each=0.1, volume=0.4):
    out = []
    for f in freqs:
        out += tone_sweep(f, f, each, volume, square=True)
    return out


SOUNDS = {
    "laser": lambda: tone_sweep(1400, 300, 0.18, 0.35, square=True),
    "shoot": lambda: tone_sweep(600, 150, 0.15, 0.4),
    "explosion": lambda: noise(0.5, 0.8, 2.0),
    "pop": lambda: noise(0.12, 0.7, 4.0),
    "jump": lambda: tone_sweep(300, 900, 0.15, 0.4),
    "hit": lambda: tone_sweep(220, 60, 0.35, 0.6, square=True),
    "coin": lambda: notes([988, 1319], 0.08),
    "win": lambda: notes([523, 659, 784, 1047], 0.12),
}


# ------------------------------------------------------------
# الصور
# ------------------------------------------------------------
def img_basket():
    s = new_surface(90, 60)
    brown, dark = (170, 110, 50), (110, 65, 25)
    pygame.draw.polygon(s, brown, [(0, 10), (90, 10), (75, 60), (15, 60)])
    for x in range(15, 80, 15):
        pygame.draw.line(s, dark, (x, 12), (x - (x - 45) // 5, 58), 3)
    pygame.draw.line(s, dark, (6, 30), (84, 30), 3)
    pygame.draw.rect(s, dark, (0, 6, 90, 8), border_radius=4)
    return s


def img_apple():
    s = new_surface(40, 44)
    pygame.draw.circle(s, (220, 30, 40), (14, 26), 14)
    pygame.draw.circle(s, (220, 30, 40), (26, 26), 14)
    pygame.draw.circle(s, (255, 140, 140), (12, 21), 4)
    pygame.draw.line(s, (100, 60, 20), (20, 14), (22, 3), 3)
    pygame.draw.ellipse(s, (40, 170, 60), (23, 3, 14, 8))
    return s


def img_bomb():
    s = new_surface(40, 46)
    pygame.draw.circle(s, (30, 30, 40), (20, 27), 17)
    pygame.draw.circle(s, (110, 110, 130), (13, 21), 4)
    pygame.draw.rect(s, (60, 60, 70), (16, 6, 8, 6))
    pygame.draw.line(s, (180, 140, 80), (20, 6), (27, 1), 2)
    pygame.draw.circle(s, (255, 200, 0), (28, 2), 2)
    return s


def img_balloon(color):
    s = new_surface(60, 90)
    pygame.draw.ellipse(s, color, (2, 0, 56, 66))
    light = tuple(min(255, c + 90) for c in color)
    pygame.draw.ellipse(s, light, (12, 10, 12, 20))
    pygame.draw.polygon(s, color, [(30, 64), (24, 72), (36, 72)])
    pts = [(30 + 5 * math.sin(i / 3), 72 + i) for i in range(18)]
    pygame.draw.lines(s, (90, 90, 90), False, pts, 2)
    return s


def img_ship():
    s = new_surface(60, 60)
    pygame.draw.polygon(s, (90, 160, 255), [(30, 0), (52, 50), (30, 40), (8, 50)])
    pygame.draw.polygon(s, (40, 90, 200), [(8, 50), (0, 58), (20, 46)])
    pygame.draw.polygon(s, (40, 90, 200), [(52, 50), (60, 58), (40, 46)])
    pygame.draw.ellipse(s, (200, 240, 255), (24, 14, 12, 18))
    pygame.draw.polygon(s, (255, 160, 0), [(24, 44), (36, 44), (30, 58)])
    return s


def img_laser():
    s = new_surface(6, 22)
    pygame.draw.rect(s, (255, 255, 120), (0, 0, 6, 22), border_radius=3)
    pygame.draw.rect(s, (255, 255, 255), (2, 2, 2, 18))
    return s


def img_alien(frame):
    s = new_surface(50, 40)
    green = (90, 220, 90)
    pygame.draw.ellipse(s, green, (5, 0, 40, 28))
    pygame.draw.circle(s, (255, 255, 255), (18, 12), 6)
    pygame.draw.circle(s, (255, 255, 255), (32, 12), 6)
    pygame.draw.circle(s, (0, 0, 0), (18, 13), 3)
    pygame.draw.circle(s, (0, 0, 0), (32, 13), 3)
    if frame == 1:
        legs = [((12, 24), (4, 38)), ((25, 26), (25, 38)), ((38, 24), (46, 38))]
    else:
        legs = [((12, 24), (14, 38)), ((25, 26), (20, 38)), ((38, 24), (36, 38))]
    for a, b in legs:
        pygame.draw.line(s, green, a, b, 4)
    return s


def img_rocket(fire):
    s = new_surface(70, 36)
    if fire:
        pygame.draw.polygon(s, (255, 120, 0), [(14, 8), (14, 28), (0, 18)])
        pygame.draw.polygon(s, (255, 230, 0), [(14, 12), (14, 24), (5, 18)])
    pygame.draw.rect(s, (230, 230, 240), (14, 8, 40, 20), border_radius=6)
    pygame.draw.polygon(s, (220, 40, 40), [(54, 8), (70, 18), (54, 28)])
    pygame.draw.polygon(s, (220, 40, 40), [(16, 8), (26, 8), (16, 0)])
    pygame.draw.polygon(s, (220, 40, 40), [(16, 28), (26, 28), (16, 36)])
    pygame.draw.circle(s, (80, 170, 255), (40, 18), 5)
    return s


def img_cannon():
    s = new_surface(90, 90)
    pygame.draw.rect(s, (70, 70, 80), (45, 37, 44, 16), border_radius=4)
    pygame.draw.rect(s, (40, 40, 50), (82, 35, 8, 20))
    pygame.draw.circle(s, (100, 100, 115), (45, 45), 22)
    pygame.draw.circle(s, (60, 60, 70), (45, 45), 22, 4)
    return s


def img_ball():
    s = new_surface(16, 16)
    pygame.draw.circle(s, (30, 30, 30), (8, 8), 8)
    pygame.draw.circle(s, (120, 120, 120), (5, 5), 2)
    return s


def img_enemy():
    s = new_surface(44, 44)
    pts = []
    for i in range(16):
        r = 21 if i % 2 == 0 else 13
        a = i * math.pi / 8
        pts.append((22 + r * math.cos(a), 22 + r * math.sin(a)))
    pygame.draw.polygon(s, (160, 60, 200), pts)
    pygame.draw.circle(s, (255, 255, 255), (16, 19), 5)
    pygame.draw.circle(s, (255, 255, 255), (28, 19), 5)
    pygame.draw.circle(s, (0, 0, 0), (17, 20), 2)
    pygame.draw.circle(s, (0, 0, 0), (29, 20), 2)
    return s


def img_wall():
    s = new_surface(40, 40)
    s.fill((120, 60, 40))
    mortar = (200, 180, 160)
    for y in (0, 13, 26, 39):
        pygame.draw.line(s, mortar, (0, y), (40, y), 2)
    for row, y in enumerate((0, 13, 26)):
        off = 0 if row % 2 == 0 else 10
        for x in range(off, 40, 20):
            pygame.draw.line(s, mortar, (x, y), (x, y + 13), 2)
    return s


def img_player():
    s = new_surface(40, 40)
    pygame.draw.circle(s, (255, 210, 120), (20, 20), 16)
    pygame.draw.rect(s, (40, 120, 220), (6, 4, 28, 8), border_radius=4)
    pygame.draw.circle(s, (0, 0, 0), (14, 19), 3)
    pygame.draw.circle(s, (0, 0, 0), (26, 19), 3)
    pygame.draw.arc(s, (0, 0, 0), (12, 18, 16, 12), math.pi + 0.3, 2 * math.pi - 0.3, 2)
    return s


def img_coin():
    s = new_surface(40, 40)
    pygame.draw.circle(s, (200, 150, 0), (20, 20), 12)
    pygame.draw.circle(s, (255, 215, 0), (20, 20), 10)
    pygame.draw.rect(s, (200, 150, 0), (18, 13, 4, 14))
    return s


def img_door():
    s = new_surface(40, 40)
    pygame.draw.rect(s, (110, 70, 30), (6, 2, 28, 38), border_top_left_radius=14,
                     border_top_right_radius=14)
    pygame.draw.rect(s, (80, 45, 15), (6, 2, 28, 38), 3, border_top_left_radius=14,
                     border_top_right_radius=14)
    pygame.draw.circle(s, (255, 215, 0), (28, 24), 3)
    return s


def img_guard():
    s = new_surface(40, 40)
    pygame.draw.rect(s, (220, 50, 50), (4, 6, 32, 30), border_radius=8)
    pygame.draw.polygon(s, (220, 50, 50), [(4, 10), (10, 0), (16, 8)])
    pygame.draw.polygon(s, (220, 50, 50), [(36, 10), (30, 0), (24, 8)])
    pygame.draw.line(s, (0, 0, 0), (10, 14), (18, 18), 3)
    pygame.draw.line(s, (0, 0, 0), (30, 14), (22, 18), 3)
    pygame.draw.circle(s, (255, 255, 0), (15, 21), 3)
    pygame.draw.circle(s, (255, 255, 0), (25, 21), 3)
    pygame.draw.rect(s, (0, 0, 0), (12, 28, 16, 4))
    return s


# ------------------------------------------------------------
# مين محتاج إيه
# ------------------------------------------------------------
PLAN = {
    "session07": {
        "images": {"basket": img_basket, "apple": img_apple, "bomb": img_bomb},
        "sounds": [],
    },
    "session08": {
        "images": {
            "balloon_red": lambda: img_balloon((230, 50, 60)),
            "balloon_blue": lambda: img_balloon((50, 110, 230)),
            "balloon_green": lambda: img_balloon((50, 190, 80)),
            "balloon_gold": lambda: img_balloon((240, 190, 0)),
        },
        "sounds": [],
    },
    "session09": {
        "images": {
            "ship": img_ship,
            "laser": img_laser,
            "alien1": lambda: img_alien(1),
            "alien2": lambda: img_alien(2),
        },
        "sounds": ["laser", "explosion", "pop"],
    },
    "session10": {
        "images": {
            "rocket": lambda: img_rocket(False),
            "rocket_fire": lambda: img_rocket(True),
        },
        "sounds": ["jump", "hit", "coin"],
    },
    "session11": {
        "images": {"cannon": img_cannon, "ball": img_ball, "enemy": img_enemy},
        "sounds": ["shoot", "explosion", "hit"],
    },
    "session12": {
        "images": {
            "wall": img_wall,
            "player": img_player,
            "coin": img_coin,
            "door": img_door,
            "guard": img_guard,
        },
        "sounds": ["coin", "win", "hit"],
    },
}


def main():
    pygame.init()
    for session, stuff in PLAN.items():
        for name, maker in stuff["images"].items():
            save_image(session, name, maker())
        for name in stuff["sounds"]:
            save_sound(session, name, SOUNDS[name]())
        print("✔", session, "جاهز")
    print("خلصنا! كل الصور والأصوات اتعملت.")


if __name__ == "__main__":
    main()
