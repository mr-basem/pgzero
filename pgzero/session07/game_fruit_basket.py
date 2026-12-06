# ==========================================================
#  السيشن 7 — سلة الفواكه 🍎🧺
#  بنتعلم: Actor + فولدر images + صفات خاصة للـ Actor
#
#  ⚠️ لازم فولدر images يبقى جنب الملف ده وفيه:
#     basket.png  apple.png  bomb.png
# ==========================================================

import pgzrun
import random

WIDTH = 800
HEIGHT = 600
TITLE = "Fruit Basket"

# ---------- السلة: Actor ----------
basket = Actor("basket")
BASKET_SPEED = 9

# ---------- لستة الحاجات اللي بتنزل (تفاح + قنابل) ----------
items = []

# ---------- متغيرات اللعبة ----------
score = 0
lives = 3
bomb_chance = 15        # من كل 100 حاجة بتنزل، كام قنبلة؟
game_over = False


def reset():
    global score, lives, bomb_chance, game_over
    basket.midbottom = (WIDTH // 2, HEIGHT - 10)
    items.clear()
    score = 0
    lives = 3
    bomb_chance = 15
    game_over = False


# ---------- نضيف تفاحة أو قنبلة ----------
def add_item():
    if random.randint(1, 100) <= bomb_chance:
        item = Actor("bomb")
        item.kind = "bomb"          # 👈 صفة خاصة: نوعه إيه
    else:
        item = Actor("apple")
        item.kind = "apple"

    item.x = random.randint(30, WIDTH - 30)
    item.bottom = 0                 # يبدأ فوق الشاشة على طول
    item.speed = random.randint(3, 6)   # 👈 صفة خاصة: كل واحد بسرعته
    items.append(item)


# ---------- حركة السلة بالكيبورد ----------
def move_basket():
    if keyboard.left:
        basket.x -= BASKET_SPEED
    if keyboard.right:
        basket.x += BASKET_SPEED
    if basket.left < 0:
        basket.left = 0
    if basket.right > WIDTH:
        basket.right = WIDTH


# ---------- أو بالماوس! ----------
def on_mouse_move(pos):
    if not game_over:
        basket.x = pos[0]


# ---------- المخ ----------
def update():
    global score, lives, bomb_chance, game_over

    if game_over:
        return

    move_basket()

    # حاجة جديدة بتنزل (فرصة 3% كل فريم)
    if random.randint(1, 100) <= 3:
        add_item()

    for item in items[:]:
        item.y += item.speed            # كل واحد بسرعته

        if basket.colliderect(item):
            items.remove(item)
            if item.kind == "apple":
                score += 1
                # كل 5 تفاحات: القنابل تكتر (لحد 50%)
                if score % 5 == 0 and bomb_chance < 50:
                    bomb_chance += 5
            else:
                lives -= 1              # 💣 بووم!

        elif item.top > HEIGHT:
            items.remove(item)          # وقع برّه — نشيله

    if lives <= 0:
        game_over = True


def on_key_down(key):
    if key == keys.SPACE and game_over:
        reset()


# ---------- الرسام ----------
def draw():
    screen.fill((180, 225, 255))            # سما
    screen.draw.filled_rect(Rect((0, 560), (WIDTH, 40)), (90, 180, 90))   # عشب

    for item in items:
        item.draw()
    basket.draw()

    screen.draw.text("Apples: " + str(score), (15, 10), fontsize=40, color="darkred")
    screen.draw.text("Lives: " + str(lives), (650, 10), fontsize=40, color="black")

    if game_over:
        screen.draw.filled_rect(Rect((150, 200), (500, 200)), "white")
        screen.draw.rect(Rect((150, 200), (500, 200)), "black")
        screen.draw.text("BOOM! Game Over", center=(400, 250), fontsize=60, color="red")
        screen.draw.text("Apples: " + str(score), center=(400, 310), fontsize=45,
                         color="darkred")
        screen.draw.text("SPACE = play again", center=(400, 360), fontsize=32,
                         color="gray")


reset()
pgzrun.go()


# ==========================================================
#  🏆 تحديات:
#  ⭐     ارسم apple.png بنفسك (50×50 تقريباً) واستبدل القديمة.
#  ⭐     خلّي السلة أسرع لما تمسك Shift.
#  ⭐⭐   ضيف فاكهة جديدة (ارسم banana.png) — kind = "banana" وبتدي 3 نقط.
#  ⭐⭐   القنبلة لما تلمس الأرض تغيّر صورتها لـ apple وتطلع لفوق تاني 😄
#  ⭐⭐⭐ لما تمسك تفاحة اعرض "+1" في مكانها يطلع لفوق ويختفي
#         (لستة texts كل عنصر فيها [x, y, عمر]).
# ==========================================================
