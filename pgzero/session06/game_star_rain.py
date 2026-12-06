# ==========================================================
#  السيشن 6 — مطر النجوم 🌠
#  بنتعلم: Lists + append + remove + for + [:]
# ==========================================================

import pgzrun
import random

WIDTH = 800
HEIGHT = 600
TITLE = "Star Rain"

# ---------- السلة ----------
basket = Rect((0, 0), (100, 30))
BASKET_SPEED = 8

# ---------- اللستات ----------
stars = []      # كل النجوم اللي بتنزل
rocks = []      # كل الصخور اللي بتنزل

# ---------- متغيرات اللعبة ----------
score = 0
lives = 5
fall_speed = 3
game_over = False


def reset():
    global score, lives, fall_speed, game_over
    basket.midbottom = (WIDTH // 2, HEIGHT - 20)
    stars.clear()       # فضّي اللستة
    rocks.clear()
    score = 0
    lives = 5
    fall_speed = 3
    game_over = False


# ---------- نضيف نجمة / صخرة في مكان عشوائي فوق ----------
def add_star():
    x = random.randint(0, WIDTH - 20)
    stars.append(Rect((x, -20), (20, 20)))


def add_rock():
    x = random.randint(0, WIDTH - 36)
    rocks.append(Rect((x, -36), (36, 36)))


# ---------- حركة السلة ----------
def move_basket():
    if keyboard.left:
        basket.x -= BASKET_SPEED
    if keyboard.right:
        basket.x += BASKET_SPEED
    if basket.left < 0:
        basket.left = 0
    if basket.right > WIDTH:
        basket.right = WIDTH


# ---------- المخ ----------
def update():
    global score, lives, fall_speed, game_over

    if game_over:
        return

    move_basket()

    # 🎲 نولّد نجوم وصخور بشكل عشوائي
    if random.randint(1, 100) <= 2:       # 2% كل فريم (تقريباً نجمة كل ثانية)
        add_star()
    if random.randint(1, 100) <= 1:       # 1% كل فريم
        add_rock()

    # ⭐ النجوم — لاحظ [:] علشان هنشيل وإحنا بنلف
    for star in stars[:]:
        star.y += fall_speed

        if star.colliderect(basket):
            # مسكتها!
            stars.remove(star)
            score += 1
            if score % 10 == 0:          # كل 10 نجوم: أسرع
                fall_speed += 0.5

        elif star.top > HEIGHT:
            # وقعت على الأرض 💔
            stars.remove(star)
            lives -= 1

    # 🪨 الصخور
    for rock in rocks[:]:
        rock.y += fall_speed + 1          # الصخور أسرع شوية

        if rock.colliderect(basket):
            rocks.remove(rock)
            lives -= 1
        elif rock.top > HEIGHT:
            rocks.remove(rock)            # وقعت؟ عادي، مفيش عقاب

    # 💀 خلصت القلوب؟
    if lives <= 0:
        game_over = True


def on_key_down(key):
    if key == keys.SPACE and game_over:
        reset()


# ---------- رسم نجمة صغيرة (مربع + خطوط) ----------
def draw_star(r):
    cx, cy = r.center
    screen.draw.filled_circle((cx, cy), 8, "yellow")
    screen.draw.line((cx - 12, cy), (cx + 12, cy), "yellow")
    screen.draw.line((cx, cy - 12), (cx, cy + 12), "yellow")


# ---------- الرسام ----------
def draw():
    screen.fill((10, 10, 35))

    # النجوم
    for star in stars:
        draw_star(star)

    # الصخور
    for rock in rocks:
        screen.draw.filled_circle(rock.center, 18, "dimgray")
        screen.draw.filled_circle((rock.centerx - 5, rock.centery - 5), 5, "gray")

    # السلة
    screen.draw.filled_rect(basket, "saddlebrown")
    screen.draw.filled_rect(Rect((basket.x, basket.y), (basket.width, 6)), "peru")

    # السكور والقلوب
    screen.draw.text("Stars: " + str(score), (15, 10), fontsize=40, color="yellow")
    for i in range(lives):
        screen.draw.filled_circle((760 - i * 35, 28), 12, "red")

    if game_over:
        screen.draw.text("GAME OVER", center=(400, 260), fontsize=90, color="red")
        screen.draw.text("You caught " + str(score) + " stars!", center=(400, 330),
                         fontsize=45, color="white")
        screen.draw.text("Press SPACE to play again", center=(400, 390),
                         fontsize=35, color="gray")


reset()
pgzrun.go()


# ==========================================================
#  🏆 تحديات:
#  ⭐     اعرض عدد النجوم اللي على الشاشة دلوقتي: len(stars).
#  ⭐     خلّي النجوم تتولد أكتر كل ما السكور يزيد.
#  ⭐⭐   ضيف لستة hearts — قلوب نادرة لو مسكتها lives += 1 (بحد أقصى 5).
#  ⭐⭐   خلّي السلة تكبر شوية كل 20 نجمة.
#  ⭐⭐⭐ خلّي كل نجمة ليها سرعة مختلفة:
#         خزّن كل نجمة كـ [rect, speed] جوه اللستة بدل rect بس.
# ==========================================================
