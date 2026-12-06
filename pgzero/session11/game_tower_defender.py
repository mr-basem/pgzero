# ==========================================================
#  السيشن 11 — حارس البرج 🏰
#  بنتعلم: angle + angle_to + distance_to + sin/cos + animate()
#
#  ⚠️ لازم يبقى جنب الملف:
#     images/  cannon.png  ball.png  enemy.png
#     sounds/  shoot.wav  explosion.wav  hit.wav
# ==========================================================

import pgzrun
import random
import math

WIDTH = 800
HEIGHT = 600
TITLE = "Tower Defender"
CENTER = (WIDTH // 2, HEIGHT // 2)

# ---------- المدفع ----------
cannon = Actor("cannon", pos=CENTER)
BALL_SPEED = 11

# ---------- اللستات ----------
balls = []          # القذايف
enemies = []        # الأعداء الماشيين
dying = []          # الأعداء اللي بيلفوا ويختفوا (animate)

# ---------- اللعبة ----------
game_state = "menu"
score = 0
tower_hp = 5
spawn_time = 1.5    # كل كام ثانية عدو جديد


def reset():
    global score, tower_hp, spawn_time
    balls.clear()
    enemies.clear()
    dying.clear()
    score = 0
    tower_hp = 5
    spawn_time = 1.5
    cannon.pos = CENTER


# ==========================================================
#  الأعداء
# ==========================================================
def add_enemy():
    enemy = Actor("enemy")
    # اختار طرف عشوائي من الأربعة
    side = random.choice(["top", "bottom", "left", "right"])
    if side == "top":
        enemy.pos = (random.randint(0, WIDTH), -30)
    elif side == "bottom":
        enemy.pos = (random.randint(0, WIDTH), HEIGHT + 30)
    elif side == "left":
        enemy.pos = (-30, random.randint(0, HEIGHT))
    else:
        enemy.pos = (WIDTH + 30, random.randint(0, HEIGHT))
    enemy.speed = random.uniform(1.0, 1.8) + score / 200   # بيسرعوا مع السكور
    enemies.append(enemy)


def spawn_loop():
    # عدو جديد، وبعدين احجز اللي بعده بوقت أقل شوية
    global spawn_time
    add_enemy()
    if spawn_time > 0.5:
        spawn_time -= 0.03
    clock.schedule(spawn_loop, spawn_time)


# العدو اتضرب: يلف ويطلع لفوق ويختفي ✨
def kill_enemy(enemy):
    enemies.remove(enemy)
    dying.append(enemy)

    def gone():                 # فانكشن صغيرة جوه فانكشن
        if enemy in dying:
            dying.remove(enemy)

    animate(enemy, tween="accelerate", duration=0.4,
            angle=360, y=enemy.y - 40, on_finished=gone)


# ==========================================================
#  بداية / نهاية
# ==========================================================
def start_game():
    global game_state
    reset()
    game_state = "play"
    clock.unschedule(spawn_loop)
    clock.schedule(spawn_loop, 1.0)


def end_game():
    global game_state
    game_state = "over"
    clock.unschedule(spawn_loop)
    sounds.explosion.play()


# ==========================================================
#  الأحداث
# ==========================================================
def on_mouse_move(pos):
    # 👀 المدفع دايماً بيبص على الماوس
    if game_state == "play":
        cannon.angle = cannon.angle_to(pos)


def on_mouse_down(pos):
    if game_state != "play":
        start_game()
        return
    cannon.angle = cannon.angle_to(pos)
    shoot()


def on_key_down(key):
    if key == keys.SPACE:
        if game_state == "play":
            shoot()
        else:
            start_game()


def shoot():
    angle_rad = math.radians(cannon.angle)
    dx = math.cos(angle_rad)
    dy = -math.sin(angle_rad)          # سالب لأن y بيزيد لتحت!

    # القذيفة تطلع من بوز المدفع (45 بيكسل من النص)
    ball = Actor("ball")
    ball.pos = (CENTER[0] + dx * 45, CENTER[1] + dy * 45)
    ball.dx = dx * BALL_SPEED
    ball.dy = dy * BALL_SPEED
    balls.append(ball)
    sounds.shoot.play()

    # 💥 ارتداد: ارجع المدفع لورا شوية، و animate يرجّعه لمكانه بنعومة
    cannon.pos = (CENTER[0] - dx * 8, CENTER[1] - dy * 8)
    animate(cannon, tween="decelerate", duration=0.15, pos=CENTER)


# ==========================================================
#  update
# ==========================================================
def update():
    global score, tower_hp

    if game_state != "play":
        return

    # 🔵 القذايف
    for ball in balls[:]:
        ball.x += ball.dx
        ball.y += ball.dy
        # خرجت برّه الشاشة؟
        if ball.x < -20 or ball.x > WIDTH + 20 or ball.y < -20 or ball.y > HEIGHT + 20:
            balls.remove(ball)

    # 👾 الأعداء ماشيين ناحية المدفع
    for enemy in enemies[:]:
        d = enemy.distance_to(CENTER)
        if d < 40:
            # وصل للبرج! 💔
            enemies.remove(enemy)
            tower_hp -= 1
            sounds.hit.play()
            if tower_hp <= 0:
                end_game()
                return
            continue
        enemy.x += (CENTER[0] - enemy.x) / d * enemy.speed
        enemy.y += (CENTER[1] - enemy.y) / d * enemy.speed
        enemy.angle += 2            # بيلفوا وهما ماشيين 🌀

    # 💥 قذيفة × عدو
    for ball in balls[:]:
        for enemy in enemies[:]:
            if ball.colliderect(enemy):
                balls.remove(ball)
                kill_enemy(enemy)
                sounds.explosion.play()
                score += 1
                break


# ==========================================================
#  draw
# ==========================================================
def draw():
    screen.fill((35, 60, 45))

    # دواير المدى حوالين البرج
    screen.draw.circle(CENTER, 120, (60, 90, 70))
    screen.draw.circle(CENTER, 240, (50, 80, 60))
    # قاعدة البرج
    screen.draw.filled_circle(CENTER, 38, (120, 110, 100))

    for enemy in enemies:
        enemy.draw()
    for enemy in dying:
        enemy.draw()
    for ball in balls:
        ball.draw()
    cannon.draw()

    # HUD
    screen.draw.text("Score: " + str(score), (15, 10), fontsize=40, color="white")
    screen.draw.text("Tower:", (580, 12), fontsize=34, color="white")
    for i in range(tower_hp):
        screen.draw.filled_rect(Rect((670 + i * 24, 14), (18, 24)), "tomato")

    if game_state == "menu":
        screen.draw.text("TOWER DEFENDER", center=(400, 150), fontsize=80, color="gold")
        screen.draw.text("Aim with the mouse - CLICK to fire", center=(400, 460),
                         fontsize=36, color="white")
        screen.draw.text("Click to start", center=(400, 510), fontsize=40, color="yellow")

    if game_state == "over":
        screen.draw.text("THE TOWER FELL!", center=(400, 150), fontsize=80, color="red")
        screen.draw.text("Score: " + str(score), center=(400, 460), fontsize=50,
                         color="white")
        screen.draw.text("Click to play again", center=(400, 510), fontsize=36,
                         color="lightgray")


pgzrun.go()


# ==========================================================
#  🏆 تحديات:
#  ⭐     غيّر tween موت العدو لـ "bounce_end" أو "out_elastic".
#  ⭐     خلّي المدفع يلف لوحده (cannon.angle += 3) لما يكون في المنيو.
#  ⭐⭐   ضرب ثلاثي: 3 قذايف بزوايا angle-15 و angle و angle+15
#         (حوّل shoot لـ shoot_at(angle) وناديها 3 مرات).
#  ⭐⭐   عدو قوي enemy.hp = 3 لونه مختلف — محتاج 3 قذايف.
#  ⭐⭐⭐ مدفع آلي: زرار A يخلّي المدفع يدوّر على أقرب عدو (distance_to)
#         ويبصله ويضرب كل نص ثانية (clock.schedule_interval).
# ==========================================================
