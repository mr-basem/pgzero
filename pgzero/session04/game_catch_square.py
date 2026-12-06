# ==========================================================
#  السيشن 4 — اصطاد المربع 🎯
#  بنتعلم: on_mouse_down + on_mouse_move + collidepoint + random
# ==========================================================

import pgzrun
import random

WIDTH = 800
HEIGHT = 600
TITLE = "Catch the Square"

# ---------- الهدف ----------
target = Rect((350, 250), (100, 100))
target_color = "orange"
COLORS = ["orange", "red", "yellow", "lime", "cyan", "magenta", "white"]

# ---------- اللعبة ----------
score = 0
misses = 0
MAX_MISSES = 10
game_over = False

# ---------- التايمر (بالفريمات) ----------
time_limit = 120        # 120 فريم = ثانيتين
timer = time_limit

# ---------- مكان الماوس (للنيشان) ----------
mouse_x = 0
mouse_y = 0


# ---------- حرّك الهدف لمكان عشوائي ----------
def move_target():
    global target_color, timer
    target.x = random.randint(0, WIDTH - target.width)
    target.y = random.randint(60, HEIGHT - target.height)   # 60 علشان مانغطيش السكور
    target_color = random.choice(COLORS)
    timer = time_limit


# ---------- دوسة الماوس ----------
def on_mouse_down(pos, button):
    global score, misses, time_limit, game_over

    if game_over:
        return              # اللعبة خلصت؟ متعملش حاجة

    if target.collidepoint(pos):
        # 🎯 إصابة!
        score += 1

        # اللعبة تصعب: المربع يصغر (لحد 30) والوقت يقصر (لحد 40 فريم)
        if target.width > 30:
            target.width -= 5
            target.height -= 5
        if time_limit > 40:
            time_limit -= 5

        move_target()
    else:
        # ❌ فاتتك
        misses += 1
        if misses >= MAX_MISSES:
            game_over = True


# ---------- حركة الماوس ----------
def on_mouse_move(pos):
    global mouse_x, mouse_y
    mouse_x, mouse_y = pos


# ---------- زرار R = العب تاني ----------
def on_key_down(key):
    global score, misses, game_over, time_limit
    if key == keys.R and game_over:
        score = 0
        misses = 0
        time_limit = 120
        target.width = 100
        target.height = 100
        game_over = False
        move_target()


# ---------- المخ ----------
def update():
    global timer, misses, game_over
    if game_over:
        return

    # التايمر بينقص كل فريم
    timer -= 1
    if timer <= 0:
        misses += 1          # اتأخرت = غلطة
        move_target()        # والمربع يهرب!
        if misses >= MAX_MISSES:
            game_over = True


# ---------- الرسام ----------
def draw():
    screen.fill((30, 30, 50))

    if game_over:
        screen.draw.text("GAME OVER", center=(400, 250), fontsize=90, color="red")
        screen.draw.text("Score: " + str(score), center=(400, 330),
                         fontsize=50, color="white")
        screen.draw.text("Press R to play again", center=(400, 400),
                         fontsize=35, color="gray")
        return

    # الهدف
    screen.draw.filled_rect(target, target_color)
    screen.draw.rect(target, "white")

    # شريط الوقت فوق الهدف: بيقصر مع الوقت
    bar_width = target.width * timer / time_limit
    screen.draw.filled_rect(Rect((target.x, target.y - 12), (bar_width, 6)), "lime")

    # النيشان الأحمر مع الماوس
    screen.draw.circle((mouse_x, mouse_y), 15, "red")
    screen.draw.line((mouse_x - 22, mouse_y), (mouse_x + 22, mouse_y), "red")
    screen.draw.line((mouse_x, mouse_y - 22), (mouse_x, mouse_y + 22), "red")

    # السكور والغلطات
    screen.draw.text("Score: " + str(score), (20, 15), fontsize=40, color="white")
    screen.draw.text("Misses: " + str(misses) + "/" + str(MAX_MISSES), (560, 15),
                     fontsize=40, color="salmon")


move_target()    # أول مكان للهدف
pgzrun.go()


# ==========================================================
#  🏆 تحديات:
#  ⭐     خلّي الضغط بالزرار اليمين (button == mouse.RIGHT) يدي نقطتين.
#  ⭐     لما السكور يوصل 20 اكتب "YOU WIN!" ووقّف اللعبة.
#  ⭐⭐   اعمل مربع أسود تاني (bomb = Rect(...)) لو دوست عليه تخسر 3 نقط.
#  ⭐⭐   احفظ أعلى سكور (high_score) واعرضه في شاشة Game Over.
#  ⭐⭐⭐ خلّي المربع يتحرك ببطء طول الوقت (زي الكورة في سيشن 2) وهو بيترد من الحيطان.
# ==========================================================
