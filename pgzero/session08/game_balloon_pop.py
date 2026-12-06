# ==========================================================
#  السيشن 8 — فرقع البلالين 🎈
#  بنتعلم: clock.schedule + schedule_interval + unschedule
#           + حالات اللعبة (menu / play / over)
#
#  ⚠️ لازم فولدر images فيه:
#     balloon_red.png  balloon_blue.png  balloon_green.png  balloon_gold.png
# ==========================================================

import pgzrun
import random

WIDTH = 800
HEIGHT = 600
TITLE = "Balloon Pop"

GAME_TIME = 30          # مدة اللعبة بالثواني

# ---------- حالة اللعبة ----------
game_state = "menu"     # "menu" أو "play" أو "over"

# ---------- متغيرات ----------
balloons = []
score = 0
best = 0
time_left = GAME_TIME
message = ""            # رسالة صغيرة بتظهر وتختفي


# ==========================================================
#  فانكشنز الـ clock (المنبّه بيناديها لوحده)
# ==========================================================

# ⏱️ كل ثانية
def tick():
    global time_left
    time_left -= 1
    if time_left <= 0:
        end_game()


# 🎈 كل 0.6 ثانية: بلونة جديدة
def add_balloon():
    color = random.choice(["red", "blue", "green"])
    b = Actor("balloon_" + color)
    b.x = random.randint(40, WIDTH - 40)
    b.top = HEIGHT                       # تبدأ تحت الشاشة
    b.speed = random.uniform(1.5, 3.5)   # رقم عشري عشوائي
    b.points = 1
    balloons.append(b)


# 🌟 بلونة دهبي — مرة واحدة، وبعدين تحجز للي بعدها
def add_gold():
    b = Actor("balloon_gold")
    b.x = random.randint(40, WIDTH - 40)
    b.top = HEIGHT
    b.speed = 5                          # سريعة!
    b.points = 5
    balloons.append(b)
    # نحجز دهبي تانية بعد وقت عشوائي
    clock.schedule(add_gold, random.uniform(3, 6))


# 💬 امسح الرسالة
def hide_message():
    global message
    message = ""


def show_message(text):
    global message
    message = text
    clock.unschedule(hide_message)       # لو فيه مسح قديم مستني، الغيه
    clock.schedule(hide_message, 1.0)


# ==========================================================
#  بداية ونهاية اللعبة
# ==========================================================
def start_game():
    global game_state, score, time_left
    balloons.clear()
    score = 0
    time_left = GAME_TIME
    game_state = "play"

    # 🔔 شغّل المنبهات
    clock.schedule_interval(tick, 1.0)
    clock.schedule_interval(add_balloon, 0.6)
    clock.schedule(add_gold, random.uniform(3, 6))


def end_game():
    global game_state, best
    game_state = "over"
    if score > best:
        best = score

    # 🔕 وقّف كل المنبهات
    clock.unschedule(tick)
    clock.unschedule(add_balloon)
    clock.unschedule(add_gold)


# ==========================================================
#  الأحداث
# ==========================================================
def on_key_down(key):
    if key == keys.SPACE and game_state != "play":
        start_game()


def on_mouse_down(pos):
    global score
    if game_state != "play":
        return

    # ندوّر من الآخر للأول: البلونة اللي اترسمت آخر حاجة هي اللي "فوق"
    for b in reversed(balloons):
        if b.collidepoint(pos):
            balloons.remove(b)
            score += b.points
            if b.points > 1:
                show_message("GOLD! +" + str(b.points))
            break          # فرقع بلونة واحدة بس وخلاص


def update():
    if game_state != "play":
        return

    for b in balloons[:]:
        b.y -= b.speed                 # تطلع لفوق
        if b.bottom < 0:               # هربت من فوق
            balloons.remove(b)


# ==========================================================
#  الرسم — كل حالة ليها شاشة
# ==========================================================
def draw_menu():
    screen.draw.text("BALLOON POP", center=(400, 200), fontsize=100, color="crimson")
    screen.draw.text("Click the balloons before they fly away!",
                     center=(400, 300), fontsize=36, color="black")
    screen.draw.text("Gold balloon = 5 points", center=(400, 345), fontsize=32,
                     color="darkgoldenrod")
    screen.draw.text("Press SPACE to start", center=(400, 450), fontsize=45,
                     color="navy")


def draw_play():
    for b in balloons:
        b.draw()

    screen.draw.text("Score: " + str(score), (15, 10), fontsize=45, color="navy")

    # الوقت — يحمرّ في آخر 5 ثواني
    if time_left <= 5:
        time_color = "red"
    else:
        time_color = "black"
    screen.draw.text("Time: " + str(time_left), (640, 10), fontsize=45, color=time_color)

    if message != "":
        screen.draw.text(message, center=(400, 60), fontsize=50, color="darkgoldenrod")


def draw_over():
    screen.draw.text("TIME'S UP!", center=(400, 200), fontsize=100, color="crimson")
    screen.draw.text("Score: " + str(score), center=(400, 300), fontsize=60, color="navy")
    screen.draw.text("Best: " + str(best), center=(400, 360), fontsize=40, color="black")
    screen.draw.text("Press SPACE to play again", center=(400, 450), fontsize=40,
                     color="gray")


def draw():
    screen.fill((200, 235, 255))

    if game_state == "menu":
        draw_menu()
    elif game_state == "play":
        draw_play()
    elif game_state == "over":
        draw_over()


pgzrun.go()


# ==========================================================
#  🏆 تحديات:
#  ⭐     خلّي مدة اللعبة 45 ثانية، وخلّي البلالين تطلع أسرع في آخر 10 ثواني.
#  ⭐     اعرض "+1" كرسالة كل ما تفرقع بلونة عادية.
#  ⭐⭐   ارسم balloon_black.png — لو فرقعتها تخسر 3 نقط.
#  ⭐⭐   اعمل حالة "pause": زرار P يوقف (وماتنساش unschedule) ويرجع (schedule تاني).
#  ⭐⭐⭐ Combo: لو فرقعت 3 بلالين في أقل من ثانية خد 5 بونص
#         (فكرة: عدّاد combo يرجع لصفر بـ clock.schedule بعد ثانية).
# ==========================================================
