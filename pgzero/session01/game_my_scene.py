# ==========================================================
#  السيشن 1 — منظر طبيعي 🏡☀️🌳
#  بنتعلم: draw() + الإحداثيات + الألوان + أدوات الرسم
# ==========================================================

import pgzrun  # لازم أول سطر

# ---------- إعدادات الشاشة ----------
WIDTH = 800
HEIGHT = 600
TITLE = "My Scene"


# ---------- فانكشن صغيرة بترسم شجرة ----------
# بنديها مكان الشجرة (x) وهي ترسمها
def draw_tree(x):
    # الجذع: مستطيل بني
    screen.draw.filled_rect(Rect((x - 15, 350), (30, 120)), "saddlebrown")
    # الورق: 3 دواير خضرا فوق بعض
    screen.draw.filled_circle((x, 330), 55, "forestgreen")
    screen.draw.filled_circle((x - 35, 365), 40, "forestgreen")
    screen.draw.filled_circle((x + 35, 365), 40, "forestgreen")


# ---------- فانكشن بترسم سحابة ----------
def draw_cloud(x, y):
    screen.draw.filled_circle((x, y), 30, "white")
    screen.draw.filled_circle((x + 35, y - 10), 38, "white")
    screen.draw.filled_circle((x + 75, y), 30, "white")


# ---------- الرسم ----------
def draw():
    # 1) السما (دايماً أول حاجة!)
    screen.fill("skyblue")

    # 2) الشمس: دايرة صفرا + إطار برتقاني
    screen.draw.filled_circle((680, 100), 60, "yellow")
    screen.draw.circle((680, 100), 70, "orange")

    # 3) السحاب
    draw_cloud(100, 90)
    draw_cloud(380, 140)

    # 4) الأرض: مستطيل أخضر عريض
    screen.draw.filled_rect(Rect((0, 450), (WIDTH, 150)), (80, 200, 80))

    # 5) البيت
    # الحيطة
    screen.draw.filled_rect(Rect((300, 300), (220, 170)), (240, 200, 150))
    # السقف: مثلث عملناه من خطوط كتير
    # كل خط بيبدأ من قمة السقف (410, 200) وينزل لنقطة على خط تحت
    for x in range(280, 541):
        screen.draw.line((410, 200), (x, 300), "firebrick")
    # الباب
    screen.draw.filled_rect(Rect((385, 380), (50, 90)), "sienna")
    screen.draw.filled_circle((425, 425), 5, "gold")  # أوكرة الباب
    # الشبابيك
    screen.draw.filled_rect(Rect((320, 330), (50, 45)), "lightblue")
    screen.draw.rect(Rect((320, 330), (50, 45)), "white")
    screen.draw.filled_rect(Rect((450, 330), (50, 45)), "lightblue")
    screen.draw.rect(Rect((450, 330), (50, 45)), "white")

    # 6) الشجر (بنستخدم الفانكشن اللي عملناها)
    draw_tree(130)
    draw_tree(650)

    # 7) ورود صغيرة على الأرض بـ for loop
    for x in range(40, 800, 70):
        screen.draw.filled_circle((x, 520), 8, "pink")
        screen.draw.filled_circle((x, 520), 3, "yellow")

    # 8) اسم المنظر
    screen.draw.text("My Beautiful Scene", center=(400, 570),
                     fontsize=40, color="white")


pgzrun.go()  # لازم آخر سطر


# ==========================================================
#  🏆 تحديات:
#  ⭐     خلّي المنظر بالليل: سما "midnightblue" وقمر بدل الشمس.
#  ⭐     ضيف نجوم صغيرة بـ for loop (دواير بيضا نص قطرها 2).
#  ⭐⭐   استخدم draw_tree() علشان تعمل غابة من 5 شجرات.
#  ⭐⭐   ضيف شمسك نفسها خطوط (أشعة) طالعة منها.
#  ⭐⭐⭐ ارسم قوس قزح ورا البيت بـ 7 دواير فاضية (circle) بألوان مختلفة.
# ==========================================================
