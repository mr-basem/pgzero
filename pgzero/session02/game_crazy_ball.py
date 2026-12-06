# ==========================================================
#  السيشن 2 — الكورة المجنونة ⚽
#  بنتعلم: update() + global + السرعة + الارتداد
# ==========================================================

import pgzrun

WIDTH = 800
HEIGHT = 600
TITLE = "Crazy Ball"

# ---------- متغيرات الكورة ----------
ball_x = 400        # مكان الكورة (نصها)
ball_y = 300
radius = 30         # نص القطر
speed_x = 5         # السرعة الأفقية (+ يمين / - شمال)
speed_y = 4         # السرعة الرأسية (+ تحت / - فوق)

# ---------- الألوان والعداد ----------
colors = ["orange", "red", "yellow", "lime", "cyan", "magenta", "white"]
color_index = 0
bounces = 0         # عدد الخبطات


# ---------- فانكشن بتشتغل كل ما الكورة تخبط ----------
def on_bounce():
    global color_index, bounces, speed_x, speed_y

    bounces += 1

    # غيّر اللون للي بعده في اللستة
    color_index += 1
    if color_index == len(colors):
        color_index = 0

    # كل 5 خبطات: زوّد السرعة 10% (لحد ما توصل 20 بس)
    # % معناها "باقي القسمة": bounces % 5 == 0 يعني الرقم بيقبل القسمة على 5
    if bounces % 5 == 0 and abs(speed_x) < 20:
        speed_x *= 1.1
        speed_y *= 1.1


# ---------- المخ: بيتنادى 60 مرة في الثانية ----------
def update():
    global ball_x, ball_y, speed_x, speed_y

    # 1) حرّك الكورة
    ball_x += speed_x
    ball_y += speed_y

    # 2) خبطت في الحيطة اليمين؟
    if ball_x > WIDTH - radius:
        ball_x = WIDTH - radius      # رجّعها جوه علشان ماتترعشش
        speed_x = -speed_x           # اعكس الاتجاه
        on_bounce()

    # 3) خبطت في الحيطة الشمال؟
    if ball_x < radius:
        ball_x = radius
        speed_x = -speed_x
        on_bounce()

    # 4) خبطت في الأرض؟
    if ball_y > HEIGHT - radius:
        ball_y = HEIGHT - radius
        speed_y = -speed_y
        on_bounce()

    # 5) خبطت في السقف؟
    if ball_y < radius:
        ball_y = radius
        speed_y = -speed_y
        on_bounce()


# ---------- الرسام ----------
def draw():
    screen.fill((20, 20, 40))       # خلفية كحلي غامق

    # الكورة باللون الحالي
    color = colors[color_index]
    screen.draw.filled_circle((ball_x, ball_y), radius, color)
    # لمعة صغيرة علشان تبان 3D
    screen.draw.filled_circle((ball_x - 10, ball_y - 10), 7, "white")

    # الكلام
    screen.draw.text("Bounces: " + str(bounces), (20, 20),
                     fontsize=40, color="white")
    # round(..., 1) بتقرّب الرقم لرقم عشري واحد
    screen.draw.text("Speed: " + str(round(abs(speed_x), 1)), (20, 60),
                     fontsize=30, color="gray")


pgzrun.go()


# ==========================================================
#  🏆 تحديات:
#  ⭐     خلّي الكورة تكبر 1 بيكسل كل خبطة (radius += 1) — بس ماتعديش 100!
#  ⭐     غيّر لون الخلفية مع كل خبطة كمان.
#  ⭐⭐   ضيف كورة تانية (ball2_x, ball2_y, ...) بسرعة مختلفة.
#  ⭐⭐   لما الخبطات توصل 30 اكتب "WOW!" كبيرة في نص الشاشة.
#  ⭐⭐⭐ اعمل جاذبية: في update زوّد speed_y += 0.3 كل مرة،
#        ولما تخبط في الأرض اضرب السرعة في -0.9 بدل -1. شوف هتحصل إيه!
# ==========================================================
