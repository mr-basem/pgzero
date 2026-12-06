# ==========================================================
#  السيشن 5 — جامع العملات 💰
#  بنتعلم: Rect + colliderect + عدو بيطارد + Game Over + reset
# ==========================================================

import pgzrun
import random

WIDTH = 800
HEIGHT = 600
TITLE = "Coin Collector"

# ---------- المربعات ----------
player = Rect((0, 0), (40, 40))
coin = Rect((0, 0), (24, 24))
enemy = Rect((0, 0), (44, 44))

PLAYER_SPEED = 5

# ---------- متغيرات اللعبة (قيمها الحقيقية في reset) ----------
enemy_speed = 0
score = 0
high_score = 0
game_over = False


# ---------- رجّع كل حاجة لأولها ----------
def reset():
    global enemy_speed, score, game_over
    player.center = (WIDTH // 2, HEIGHT // 2)   # اللاعب في النص
    enemy.topleft = (20, 20)                     # العدو في الركن
    enemy_speed = 1.5
    score = 0
    game_over = False
    move_coin()


# ---------- العملة تروح مكان عشوائي ----------
def move_coin():
    coin.x = random.randint(20, WIDTH - 44)
    coin.y = random.randint(60, HEIGHT - 44)


# ---------- حركة اللاعب ----------
def move_player():
    if keyboard.left:
        player.x -= PLAYER_SPEED
    if keyboard.right:
        player.x += PLAYER_SPEED
    if keyboard.up:
        player.y -= PLAYER_SPEED
    if keyboard.down:
        player.y += PLAYER_SPEED

    # الحدود — بقت سهلة بـ left/right/top/bottom
    if player.left < 0:
        player.left = 0
    if player.right > WIDTH:
        player.right = WIDTH
    if player.top < 0:
        player.top = 0
    if player.bottom > HEIGHT:
        player.bottom = HEIGHT


# ---------- العدو بيطارد اللاعب ----------
def move_enemy():
    if enemy.centerx < player.centerx:
        enemy.x += enemy_speed
    if enemy.centerx > player.centerx:
        enemy.x -= enemy_speed
    if enemy.centery < player.centery:
        enemy.y += enemy_speed
    if enemy.centery > player.centery:
        enemy.y -= enemy_speed


# ---------- المخ ----------
def update():
    global score, enemy_speed, game_over, high_score

    if game_over:
        return

    move_player()
    move_enemy()

    # 💰 مسكت العملة؟
    if player.colliderect(coin):
        score += 1
        enemy_speed += 0.2      # العدو يسرع شوية
        move_coin()

    # 👾 العدو مسكك؟
    if player.colliderect(enemy):
        game_over = True
        if score > high_score:
            high_score = score


# ---------- Space = العب تاني ----------
def on_key_down(key):
    if key == keys.SPACE and game_over:
        reset()


# ---------- الرسام ----------
def draw():
    screen.fill((25, 35, 45))

    # العملة: دايرة صفرا جوه المربع بتاعها
    screen.draw.filled_circle(coin.center, 12, "gold")
    screen.draw.circle(coin.center, 12, "orange")

    # اللاعب
    screen.draw.filled_rect(player, "dodgerblue")
    screen.draw.filled_circle((player.x + 12, player.y + 14), 5, "white")   # عين
    screen.draw.filled_circle((player.x + 28, player.y + 14), 5, "white")   # عين

    # العدو
    screen.draw.filled_rect(enemy, "crimson")
    screen.draw.line((enemy.x + 8, enemy.y + 10), (enemy.x + 18, enemy.y + 16), "black")
    screen.draw.line((enemy.x + 36, enemy.y + 10), (enemy.x + 26, enemy.y + 16), "black")

    # السكور
    screen.draw.text("Coins: " + str(score), (15, 10), fontsize=40, color="gold")
    screen.draw.text("Best: " + str(high_score), (650, 10), fontsize=40, color="white")

    if game_over:
        screen.draw.text("CAUGHT!", center=(400, 250), fontsize=100, color="crimson")
        screen.draw.text("Press SPACE to play again", center=(400, 340),
                         fontsize=40, color="white")


reset()     # جهّز اللعبة قبل ما تبدأ
pgzrun.go()


# ==========================================================
#  🏆 تحديات:
#  ⭐     خلّي اللاعب يسرع وهو ماسك Shift (keyboard.lshift).
#  ⭐     خلّي لون العدو يتغير لما يبقى أسرع من 3.
#  ⭐⭐   ضيف عملة دهب كبيرة نادرة (gold_coin) بتدي 5 نقط وبتظهر كل 10 عملات.
#  ⭐⭐   ماتخليش العملة تطلع قريب من العدو (لو قريبة، اختار مكان تاني).
#  ⭐⭐⭐ ضيف عدو تاني enemy2 يبدأ يطاردك من الركن التاني لما السكور يوصل 10.
# ==========================================================
