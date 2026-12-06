# ==========================================================
#  السيشن 9 — حارس المجرة 🚀👾
#  بنتعلم: sounds + أنيميشن بتبديل الصور + لستة طلقات
#
#  ⚠️ لازم يبقى جنب الملف:
#     images/  ship.png  laser.png  alien1.png  alien2.png
#     sounds/  laser.wav  explosion.wav  pop.wav
# ==========================================================

import pgzrun
import random
import math

WIDTH = 800
HEIGHT = 600
TITLE = "Galaxy Guard"

# ---------- السفينة ----------
ship = Actor("ship")
SHIP_SPEED = 7
MAX_LASERS = 3

# ---------- اللستات ----------
lasers = []
aliens = []
explosions = []     # كل انفجار = [x, y, size]
stars = []          # نجوم الخلفية = [x, y, speed]

# ---------- اللعبة ----------
game_state = "menu"
score = 0
lives = 3
level = 1
kills = 0           # عدد الفضائيين اللي اتضربوا في المستوى ده
alien_frame = "alien1"


# ---------- نجوم الخلفية (مرة واحدة) ----------
for i in range(80):
    stars.append([random.randint(0, WIDTH), random.randint(0, HEIGHT),
                  random.uniform(0.5, 3)])


# ==========================================================
#  clock functions
# ==========================================================

# 🎞️ أنيميشن: بدّل صورة كل الفضائيين
def switch_frame():
    global alien_frame
    if alien_frame == "alien1":
        alien_frame = "alien2"
    else:
        alien_frame = "alien1"
    for alien in aliens:
        alien.image = alien_frame


# 👾 فضائي جديد
def add_alien():
    alien = Actor(alien_frame)
    alien.x = random.randint(50, WIDTH - 50)
    alien.bottom = 0
    alien.start_x = alien.x            # المكان الأصلي (علشان التمايل)
    alien.wave = random.uniform(0, 6)  # بداية التمايل
    alien.speed = 0.8 + level * 0.3    # أسرع كل مستوى
    aliens.append(alien)


def spawn_rate():
    # كل مستوى الفضائيين بيظهروا أسرع (بس مش أسرع من 0.4 ثانية)
    return max(0.4, 1.6 - level * 0.2)


# ==========================================================
#  بداية / نهاية
# ==========================================================
def start_game():
    global game_state, score, lives, level, kills
    ship.midbottom = (WIDTH // 2, HEIGHT - 15)
    lasers.clear()
    aliens.clear()
    explosions.clear()
    score = 0
    lives = 3
    level = 1
    kills = 0
    game_state = "play"
    clock.unschedule(add_alien)
    clock.unschedule(switch_frame)
    clock.schedule_interval(add_alien, spawn_rate())
    clock.schedule_interval(switch_frame, 0.3)


def next_level():
    global level, kills
    level += 1
    kills = 0
    # غيّر سرعة ظهور الفضائيين
    clock.unschedule(add_alien)
    clock.schedule_interval(add_alien, spawn_rate())


def end_game():
    global game_state
    game_state = "over"
    clock.unschedule(add_alien)
    clock.unschedule(switch_frame)


def lose_life():
    global lives
    lives -= 1
    sounds.pop.play()
    if lives <= 0:
        end_game()


# ==========================================================
#  الأحداث
# ==========================================================
def on_key_down(key):
    if key == keys.SPACE:
        if game_state == "play":
            shoot()
        else:
            start_game()


def shoot():
    if len(lasers) >= MAX_LASERS:
        return                         # كفاية طلقات على الشاشة
    laser = Actor("laser")
    laser.midbottom = ship.midtop      # من بوز السفينة
    lasers.append(laser)
    sounds.laser.play()


# ==========================================================
#  update
# ==========================================================
def update():
    global score, kills

    # النجوم بتتحرك دايماً (حتى في المنيو) ✨
    for s in stars:
        s[1] += s[2]
        if s[1] > HEIGHT:
            s[1] = 0
            s[0] = random.randint(0, WIDTH)

    # الانفجارات بتكبر وتختفي
    for e in explosions[:]:
        e[2] += 2
        if e[2] > 40:
            explosions.remove(e)

    if game_state != "play":
        return

    # 🚀 السفينة
    if keyboard.left:
        ship.x -= SHIP_SPEED
    if keyboard.right:
        ship.x += SHIP_SPEED
    if ship.left < 0:
        ship.left = 0
    if ship.right > WIDTH:
        ship.right = WIDTH

    # 🔫 الطلقات
    for laser in lasers[:]:
        laser.y -= 10
        if laser.bottom < 0:
            lasers.remove(laser)

    # 👾 الفضائيين: ينزلوا ويتمايلوا
    for alien in aliens[:]:
        alien.y += alien.speed
        alien.wave += 0.05
        alien.x = alien.start_x + math.sin(alien.wave) * 40   # تمايل يمين وشمال

        if alien.colliderect(ship) or alien.top > HEIGHT:
            aliens.remove(alien)
            explosions.append([alien.x, alien.y, 5])
            lose_life()
            if game_state != "play":
                return

    # 💥 طلقة × فضائي (لفّتين جوه بعض)
    for laser in lasers[:]:
        for alien in aliens[:]:
            if laser.colliderect(alien):
                lasers.remove(laser)
                aliens.remove(alien)
                explosions.append([alien.x, alien.y, 5])
                sounds.explosion.play()
                score += 10 * level
                kills += 1
                if kills >= 10:
                    next_level()
                break        # ⚠️ الطلقة اتشالت — اخرج من اللفة الداخلية


# ==========================================================
#  draw
# ==========================================================
def draw():
    screen.fill((5, 5, 25))

    for s in stars:
        brightness = int(s[2] * 80)
        screen.draw.filled_circle((s[0], s[1]), 1, (brightness, brightness, brightness))

    if game_state == "menu":
        screen.draw.text("GALAXY GUARD", center=(400, 220), fontsize=90, color="cyan")
        screen.draw.text("Arrows = move    SPACE = shoot", center=(400, 320),
                         fontsize=36, color="white")
        screen.draw.text("Press SPACE to start", center=(400, 420), fontsize=45,
                         color="yellow")
        return

    for laser in lasers:
        laser.draw()
    for alien in aliens:
        alien.draw()
    for e in explosions:
        screen.draw.circle((e[0], e[1]), e[2], "orange")
        screen.draw.circle((e[0], e[1]), e[2] // 2, "yellow")

    if game_state == "play":
        ship.draw()

    screen.draw.text("Score: " + str(score), (15, 10), fontsize=36, color="white")
    screen.draw.text("Level: " + str(level), (350, 10), fontsize=36, color="cyan")
    screen.draw.text("Lives: " + str(lives), (670, 10), fontsize=36, color="salmon")

    if game_state == "over":
        screen.draw.text("GAME OVER", center=(400, 250), fontsize=100, color="red")
        screen.draw.text("Score: " + str(score), center=(400, 330), fontsize=50,
                         color="white")
        screen.draw.text("Press SPACE to play again", center=(400, 400), fontsize=36,
                         color="gray")


pgzrun.go()


# ==========================================================
#  🏆 تحديات:
#  ⭐     سجّل صوتك بنفسك واحفظه sounds/laser.wav 🎤
#  ⭐     خلّي MAX_LASERS = 5 لما المستوى يبقى 3 أو أكتر.
#  ⭐⭐   ضرب نار مزدوج: طلقتين من ship.left+10 و ship.right-10.
#  ⭐⭐   حط موسيقى في فولدر music وشغّلها بـ music.play("اسمها") أول اللعبة.
#  ⭐⭐⭐ فضائي زعيم (Boss): Actor كبير عنده boss.hp = 10، كل طلقة تنقص 1،
#         ويظهر في أول كل مستوى.
# ==========================================================
