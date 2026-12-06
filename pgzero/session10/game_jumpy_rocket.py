# ==========================================================
#  السيشن 10 — الصاروخ القافز 🚀🔥
#  بنتعلم: السرعة + الجاذبية + القفزة + عقبات بفتحات عشوائية
#
#  ⚠️ لازم يبقى جنب الملف:
#     images/  rocket.png  rocket_fire.png
#     sounds/  jump.wav  hit.wav  coin.wav
# ==========================================================

import pgzrun
import random

WIDTH = 800
HEIGHT = 600
TITLE = "Jumpy Rocket"

# ---------- الفيزيا (العب بالأرقام دي!) ----------
GRAVITY = 0.4       # الجاذبية: بتزود السرعة كل فريم
JUMP = -7.5         # القفزة: سرعة لفوق (سالبة)
MAX_FALL = 10       # أقصى سرعة وقوع

# ---------- الحيطان ----------
GAP = 190           # حجم الفتحة
WALL_WIDTH = 70
walls = []          # كل حيطة = [top_rect, bottom_rect, passed]

# ---------- الصاروخ ----------
rocket = Actor("rocket")
velocity = 0

# ---------- اللعبة ----------
game_state = "menu"
score = 0
best = 0
wall_speed = 3


def reset():
    global velocity, score, wall_speed
    rocket.pos = (180, HEIGHT // 2)
    rocket.image = "rocket"
    velocity = 0
    score = 0
    wall_speed = 3
    walls.clear()


# ==========================================================
#  clock functions
# ==========================================================
def add_wall():
    gap_y = random.randint(140, HEIGHT - 140)          # نص الفتحة
    top_height = gap_y - GAP // 2
    bottom_y = gap_y + GAP // 2
    top = Rect((WIDTH, 0), (WALL_WIDTH, top_height))
    bottom = Rect((WIDTH, bottom_y), (WALL_WIDTH, HEIGHT - bottom_y))
    walls.append([top, bottom, False])


def flame_off():
    rocket.image = "rocket"


# ==========================================================
#  بداية / نهاية
# ==========================================================
def start_game():
    global game_state
    reset()
    game_state = "play"
    clock.unschedule(add_wall)
    clock.schedule_interval(add_wall, 1.6)
    add_wall()          # أول حيطة على طول
    jump()


def crash():
    global game_state, best
    game_state = "over"
    sounds.hit.play()
    clock.unschedule(add_wall)
    if score > best:
        best = score


def jump():
    global velocity
    velocity = JUMP
    rocket.image = "rocket_fire"        # 🔥
    clock.unschedule(flame_off)
    clock.schedule(flame_off, 0.2)      # اطفي الشعلة بعد شوية
    sounds.jump.play()


# ==========================================================
#  الأحداث: Space أو كليك = قفزة
# ==========================================================
def press():
    if game_state == "play":
        jump()
    else:
        start_game()


def on_key_down(key):
    if key == keys.SPACE:
        press()


def on_mouse_down(pos):
    press()


# ==========================================================
#  update
# ==========================================================
def update():
    global velocity, score, wall_speed

    if game_state != "play":
        return

    # 1) 🌍 الجاذبية
    velocity += GRAVITY
    if velocity > MAX_FALL:
        velocity = MAX_FALL
    rocket.y += velocity

    # 2) خبط في السقف أو الأرض؟
    if rocket.top < 0 or rocket.bottom > HEIGHT:
        crash()
        return

    # 3) 🧱 الحيطان
    for wall in walls[:]:
        top, bottom, passed = wall
        top.x -= wall_speed
        bottom.x -= wall_speed

        # خبط؟
        if rocket.colliderect(top) or rocket.colliderect(bottom):
            crash()
            return

        # عدّيناها؟ (والحيطة كلها بقت ورا الصاروخ)
        if not passed and top.right < rocket.left:
            wall[2] = True                  # علّم إنها اتحسبت
            score += 1
            sounds.coin.play()
            if score % 5 == 0:
                wall_speed += 0.5           # أسرع!

        # خرجت من الشاشة؟
        if top.right < 0:
            walls.remove(wall)


# ==========================================================
#  draw
# ==========================================================
def draw_wall(r):
    screen.draw.filled_rect(r, (120, 90, 160))
    screen.draw.rect(r, (200, 170, 240))


def draw():
    screen.fill((20, 15, 50))

    # كواكب ديكور في الخلفية
    screen.draw.filled_circle((650, 120), 50, (60, 40, 110))
    screen.draw.filled_circle((120, 480), 30, (50, 60, 110))

    for top, bottom, passed in walls:
        draw_wall(top)
        draw_wall(bottom)

    rocket.draw()

    screen.draw.text(str(score), center=(400, 50), fontsize=80, color="white")

    if game_state == "menu":
        screen.draw.text("JUMPY ROCKET", center=(400, 220), fontsize=90, color="orange")
        screen.draw.text("SPACE or CLICK to fly up", center=(400, 320), fontsize=40,
                         color="white")
        screen.draw.text("Fly through the gaps!", center=(400, 370), fontsize=36,
                         color="lightgray")

    if game_state == "over":
        screen.draw.text("CRASH!", center=(400, 230), fontsize=110, color="red")
        screen.draw.text("Score: " + str(score) + "    Best: " + str(best),
                         center=(400, 320), fontsize=45, color="white")
        screen.draw.text("SPACE to try again", center=(400, 380), fontsize=36,
                         color="lightgray")


reset()
pgzrun.go()


# ==========================================================
#  🏆 تحديات:
#  ⭐     غيّر GRAVITY و JUMP و GAP — لقيت أحلى أرقام؟
#  ⭐     زرار 1 = جاذبية الأرض (0.4)، 2 = القمر (0.15)، 3 = المشتري (0.8).
#         (لازم تشيل كلمة GRAVITY من الثوابت وتخليها متغير بـ global)
#  ⭐⭐   خلّي GAP يصغر 10 كل 10 نقط (بس مش أقل من 120).
#  ⭐⭐   ضيف عملات صغيرة في نص الفتحات بتدي +3.
#  ⭐⭐⭐ خلّي الصاروخ يميل: rocket.angle = -velocity * 3
#         (السيشن الجاية هنفهم angle كويس!)
# ==========================================================
