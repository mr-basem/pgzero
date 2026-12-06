# ==========================================================
#  السيشن 3 — عربية في الطريق 🚗
#  بنتعلم: keyboard + on_key_down + حدود الشاشة + وهم الحركة
# ==========================================================

import pgzrun

WIDTH = 800
HEIGHT = 600
TITLE = "Road Car"

# ---------- الطريق ----------
ROAD_LEFT = 200          # بداية الطريق من الشمال
ROAD_WIDTH = 400         # عرض الطريق
line_offset = 0          # إزاحة خطوط الطريق (علشان تتحرك)
LINE_GAP = 80            # المسافة بين كل خط والتاني

# ---------- العربية ----------
car_x = 370              # الركن الشمال للعربية
car_y = 450
CAR_W = 60
CAR_H = 100
car_speed = 6

car_colors = ["red", "blue", "orange", "purple", "black"]
color_index = 0

# ---------- السرعة والمسافة ----------
normal_speed = 6
turbo = False            # التيربو شغال ولا لأ؟
distance = 0


# ---------- المخ ----------
def update():
    global car_x, car_y, line_offset, distance

    # 1) حركة العربية — طول ما الزرار مداس
    if keyboard.left:
        car_x -= car_speed
    if keyboard.right:
        car_x += car_speed
    if keyboard.up:
        car_y -= car_speed
    if keyboard.down:
        car_y += car_speed

    # 2) الحدود: خلّي العربية جوه الطريق
    if car_x < ROAD_LEFT:
        car_x = ROAD_LEFT
    if car_x > ROAD_LEFT + ROAD_WIDTH - CAR_W:
        car_x = ROAD_LEFT + ROAD_WIDTH - CAR_W
    if car_y < 0:
        car_y = 0
    if car_y > HEIGHT - CAR_H:
        car_y = HEIGHT - CAR_H

    # 3) الطريق بيجري (لو تيربو يبقى الضعف)
    if turbo:
        road_speed = normal_speed * 2
    else:
        road_speed = normal_speed

    line_offset += road_speed
    if line_offset >= LINE_GAP:
        line_offset = 0

    # 4) المسافة
    distance += road_speed


# ---------- دوسة واحدة ----------
def on_key_down(key):
    global turbo, color_index

    # Space = شغّل/اطفي التيربو
    if key == keys.SPACE:
        turbo = not turbo        # not بتقلب True ← → False

    # C = غيّر لون العربية
    if key == keys.C:
        color_index += 1
        if color_index == len(car_colors):
            color_index = 0


# ---------- رسم العربية ----------
def draw_car():
    color = car_colors[color_index]
    # العجل (4 مستطيلات سودا) — بنرسمها الأول علشان تبقى تحت الجسم
    for wx in (car_x - 6, car_x + CAR_W - 6):
        for wy in (car_y + 12, car_y + CAR_H - 32):
            screen.draw.filled_rect(Rect((wx, wy), (12, 22)), "black")
    # الجسم
    screen.draw.filled_rect(Rect((car_x, car_y), (CAR_W, CAR_H)), color)
    # الإزاز القدامي واللي ورا
    screen.draw.filled_rect(Rect((car_x + 8, car_y + 18), (CAR_W - 16, 20)), "lightblue")
    screen.draw.filled_rect(Rect((car_x + 8, car_y + 68), (CAR_W - 16, 15)), "lightblue")
    # لو التيربو شغال: نار ورا العربية 🔥
    if turbo:
        screen.draw.filled_circle((car_x + 15, car_y + CAR_H + 8), 8, "orange")
        screen.draw.filled_circle((car_x + CAR_W - 15, car_y + CAR_H + 8), 8, "orange")
        screen.draw.filled_circle((car_x + 15, car_y + CAR_H + 8), 4, "yellow")
        screen.draw.filled_circle((car_x + CAR_W - 15, car_y + CAR_H + 8), 4, "yellow")


# ---------- الرسام ----------
def draw():
    # الزرع
    screen.fill((60, 160, 60))
    # الطريق
    screen.draw.filled_rect(Rect((ROAD_LEFT, 0), (ROAD_WIDTH, HEIGHT)), (70, 70, 70))
    # حواف الطريق
    screen.draw.filled_rect(Rect((ROAD_LEFT - 8, 0), (8, HEIGHT)), "white")
    screen.draw.filled_rect(Rect((ROAD_LEFT + ROAD_WIDTH, 0), (8, HEIGHT)), "white")

    # خطوط النص اللي بتجري
    middle = ROAD_LEFT + ROAD_WIDTH // 2
    for y in range(-LINE_GAP, HEIGHT, LINE_GAP):
        screen.draw.filled_rect(Rect((middle - 5, y + line_offset), (10, 40)), "yellow")

    draw_car()

    # المعلومات
    screen.draw.text("Distance: " + str(distance // 10) + " m", (10, 10),
                     fontsize=30, color="white")
    if turbo:
        screen.draw.text("TURBO!", (10, 45), fontsize=40, color="orange")
    screen.draw.text("Arrows: drive", (620, 10), fontsize=24, color="white")
    screen.draw.text("SPACE: turbo", (620, 35), fontsize=24, color="white")
    screen.draw.text("C: color", (620, 60), fontsize=24, color="white")


pgzrun.go()


# ==========================================================
#  🏆 تحديات:
#  ⭐     خلّي A و D تحرك العربية كمان (keyboard.a / keyboard.d).
#  ⭐     خلّي العربية نفسها أسرع وهي في التيربو.
#  ⭐⭐   زرار H يشغّل/يطفّي فوانيس قدام العربية (lights = not lights).
#  ⭐⭐   ضيف عدّاد سرعة: "Speed: 120 km/h" في التيربو و "60 km/h" عادي.
#  ⭐⭐⭐ ارسم شجر على الزرع بيجري لتحت بنفس فكرة line_offset.
# ==========================================================
