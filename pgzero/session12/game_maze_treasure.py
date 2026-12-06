# ==========================================================
#  السيشن 12 — المشروع النهائي: كنز المتاهة 🗝️
#  بنجمع كل اللي اتعلمناه + حاجات جديدة:
#    - خريطة مرسومة بـ لستة strings
#    - حركة على شبكة (Grid) خانة خانة
#    - مستويات (Levels)
#    - حفظ أعلى سكور في ملف 💾
#
#  ⚠️ لازم يبقى جنب الملف:
#     images/  wall.png  player.png  coin.png  door.png  guard.png
#     sounds/  coin.wav  win.wav  hit.wav
# ==========================================================

import pgzrun
import os

TILE = 40                   # كل خانة 40×40 بيكسل
HUD = 50                    # مساحة السكور فوق
COLS = 20
ROWS = 15
WIDTH = COLS * TILE         # 800
HEIGHT = ROWS * TILE + HUD  # 650
TITLE = "Maze Treasure"

HIGHSCORE_FILE = "highscore.txt"

# ==========================================================
#  🗺️ الخرايط
#   #  = حيطة       .  = طريق       P = اللاعب
#   c  = عملة       D  = الباب      G = حارس يمين/شمال
#   V  = حارس فوق/تحت
# ==========================================================
LEVELS = [
    [
        "####################",
        "#P.....#......c....#",
        "#.####.#.####.####.#",
        "#.#c...#....#....#.#",
        "#.#.######..#.##.#.#",
        "#...#....G..#..#...#",
        "###.#.####..####.###",
        "#c..#....#.......c.#",
        "#.####.#.#.#####.#.#",
        "#......#...#...#.#.#",
        "#.######.###.#.#.#.#",
        "#..c.....G...#...#D#",
        "#.##########.#####.#",
        "#........c.........#",
        "####################",
    ],
    [
        "####################",
        "#P..#.....c#.......#",
        "#.#.#.###.##.#####.#",
        "#.#...#......#...#.#",
        "#.#####.####.#.#.#.#",
        "#.....#V...#...#...#",
        "#####.#.##.#####.###",
        "#c..#...#..#.....#c#",
        "#.#.#####.##.###.#.#",
        "#.#.......G..#c..#.#",
        "#.#######.####.###.#",
        "#...c...#......#...#",
        "###.###.#.####.#.#.#",
        "#.......#....c..G#D#",
        "####################",
    ],
    [
        "####################",
        "#P.#.......V....#c.#",
        "#..#.####.#.###.#..#",
        "#.##.#..#.#...#.##.#",
        "#....#c.#.###.#....#",
        "####.##.#...#.####.#",
        "#c.....G....#.....V#",
        "#.####.####.#.##.#.#",
        "#.#..#....#.#..#.#.#",
        "#.#.c#.##.#.##.#.###",
        "#.#.##..#...#c.#...#",
        "#...#..G#.###.####.#",
        "###.#.###...#....#.#",
        "#c....#...#...#.V.D#",
        "####################",
    ],
]

# ---------- الحاجات اللي على الخريطة ----------
level_map = []          # خريطة المستوى الحالي
walls = []              # Actors للحيطان (للرسم بس)
coins = []
guards = []
player = Actor("player")
door = Actor("door")

# ---------- متغيرات اللعبة ----------
game_state = "menu"     # menu / play / win / over
level = 0               # رقم المستوى (بيبدأ من 0 في اللستة)
score = 0
lives = 3
high_score = 0
move_cooldown = 0       # علشان الحركة ماتبقاش سريعة أوي وانت ماسك الزرار
message = ""


# ==========================================================
#  💾 أعلى سكور: قراءة وكتابة ملف
# ==========================================================
def load_high_score():
    if os.path.exists(HIGHSCORE_FILE):          # الملف موجود؟
        with open(HIGHSCORE_FILE, "r") as f:     # "r" = اقرأ
            text = f.read().strip()
            if text.isdigit():
                return int(text)
    return 0


def save_high_score():
    global high_score
    if score > high_score:
        high_score = score
        with open(HIGHSCORE_FILE, "w") as f:     # "w" = اكتب (بيمسح القديم)
            f.write(str(high_score))


# ==========================================================
#  📍 تحويل الخانة (col, row) لمكان على الشاشة (x, y)
# ==========================================================
def tile_pos(col, row):
    x = col * TILE + TILE // 2
    y = row * TILE + TILE // 2 + HUD
    return (x, y)


def is_wall(col, row):
    return level_map[row][col] == "#"


# ==========================================================
#  🏗️ بناء المستوى من الخريطة (لفّتين جوه بعض)
# ==========================================================
def load_level(n):
    global level_map
    level_map = LEVELS[n]
    walls.clear()
    coins.clear()
    guards.clear()

    for row in range(ROWS):
        for col in range(COLS):
            ch = level_map[row][col]
            pos = tile_pos(col, row)

            if ch == "#":
                walls.append(Actor("wall", pos))
            elif ch == "c":
                coin = Actor("coin", pos)
                coin.col, coin.row = col, row
                coins.append(coin)
            elif ch == "P":
                player.start = (col, row)
            elif ch == "D":
                door.pos = pos
                door.col, door.row = col, row
            elif ch == "G" or ch == "V":
                guard = Actor("guard", pos)
                guard.col, guard.row = col, row
                if ch == "G":
                    guard.dx, guard.dy = 1, 0      # يمين وشمال
                else:
                    guard.dx, guard.dy = 0, 1      # فوق وتحت
                guards.append(guard)

    place_player_at_start()


def place_player_at_start():
    player.col, player.row = player.start
    player.pos = tile_pos(player.col, player.row)


# ==========================================================
#  🚶 حركة اللاعب خانة خانة
# ==========================================================
def try_move(dc, dr):
    new_col = player.col + dc
    new_row = player.row + dr
    if is_wall(new_col, new_row):
        return                                # حيطة! ماتتحركش
    player.col, player.row = new_col, new_row
    # animate بيخلي الحركة ناعمة بدل ما ينط
    animate(player, duration=0.1, pos=tile_pos(new_col, new_row))
    after_player_move()


def after_player_move():
    global score, message
    # 💰 عملة؟
    for coin in coins[:]:
        if coin.col == player.col and coin.row == player.row:
            coins.remove(coin)
            score += 10
            sounds.coin.play()
            if len(coins) == 0:
                show_message("The door is open!")

    # 🚪 الباب (مفتوح بس لو العملات خلصت)
    if player.col == door.col and player.row == door.row and len(coins) == 0:
        level_complete()
        return

    check_guards()


# ==========================================================
#  💂 الحراس (بيتحركوا بالـ clock)
# ==========================================================
def move_guards():
    if game_state != "play":
        return
    for g in guards:
        # لو الخانة اللي قدامه حيطة، يلف ويرجع
        if is_wall(g.col + g.dx, g.row + g.dy):
            g.dx = -g.dx
            g.dy = -g.dy
        if not is_wall(g.col + g.dx, g.row + g.dy):
            g.col += g.dx
            g.row += g.dy
            animate(g, duration=0.2, pos=tile_pos(g.col, g.row))
    check_guards()


def check_guards():
    global lives
    for g in guards:
        if g.col == player.col and g.row == player.row:
            lives -= 1
            sounds.hit.play()
            if lives <= 0:
                game_over()
            else:
                show_message("Caught! Back to start")
                place_player_at_start()
            return


# ==========================================================
#  💬 رسالة بتختفي
# ==========================================================
def hide_message():
    global message
    message = ""


def show_message(text):
    global message
    message = text
    clock.unschedule(hide_message)
    clock.schedule(hide_message, 2.0)


# ==========================================================
#  🚦 حالات اللعبة
# ==========================================================
def start_game():
    global game_state, level, score, lives
    level = 0
    score = 0
    lives = 3
    load_level(level)
    game_state = "play"
    clock.unschedule(move_guards)
    clock.schedule_interval(move_guards, 0.35)
    show_message("Level 1 - collect all coins!")


def level_complete():
    global level, score, game_state
    score += 50
    sounds.win.play()
    level += 1
    if level >= len(LEVELS):
        # 🏆 خلّصت كل المستويات!
        game_state = "win"
        clock.unschedule(move_guards)
        save_high_score()
    else:
        load_level(level)
        show_message("Level " + str(level + 1) + "!")


def game_over():
    global game_state
    game_state = "over"
    clock.unschedule(move_guards)
    save_high_score()


# ==========================================================
#  ⌨️ الأحداث
# ==========================================================
def on_key_down(key):
    if key == keys.SPACE and game_state != "play":
        start_game()


def update():
    global move_cooldown
    if game_state != "play":
        return

    # الحركة وانت ماسك الزرار: خانة كل 8 فريمات
    if move_cooldown > 0:
        move_cooldown -= 1
        return

    if keyboard.left:
        try_move(-1, 0)
    elif keyboard.right:
        try_move(1, 0)
    elif keyboard.up:
        try_move(0, -1)
    elif keyboard.down:
        try_move(0, 1)
    else:
        return              # مفيش زرار مداس
    move_cooldown = 8


# ==========================================================
#  🎨 الرسم
# ==========================================================
def draw_hud():
    screen.draw.filled_rect(Rect((0, 0), (WIDTH, HUD)), (30, 30, 40))
    screen.draw.text("Level " + str(level + 1), (15, 12), fontsize=36, color="white")
    screen.draw.text("Score: " + str(score), (170, 12), fontsize=36, color="gold")
    screen.draw.text("Coins left: " + str(len(coins)), (380, 12), fontsize=36,
                     color="khaki")
    screen.draw.text("Lives: " + str(lives), (650, 12), fontsize=36, color="salmon")


def draw_center_box(title, title_color, lines):
    screen.draw.filled_rect(Rect((100, 180), (600, 300)), (20, 20, 30))
    screen.draw.rect(Rect((100, 180), (600, 300)), "gold")
    screen.draw.text(title, center=(400, 250), fontsize=80, color=title_color)
    y = 330
    for line in lines:
        screen.draw.text(line, center=(400, y), fontsize=36, color="white")
        y += 45


def draw():
    screen.fill((50, 45, 40))

    if game_state == "menu":
        draw_center_box("MAZE TREASURE", "gold", [
            "Collect all coins to open the door",
            "Avoid the guards!",
            "Best: " + str(high_score) + "     SPACE to start",
        ])
        return

    for w in walls:
        w.draw()
    door.draw()
    if len(coins) > 0:
        # الباب مقفول: قفل صغير
        screen.draw.filled_rect(Rect((door.x - 6, door.y - 4), (12, 10)), "gray")
    for coin in coins:
        coin.draw()
    for g in guards:
        g.draw()
    player.draw()

    draw_hud()

    if message != "":
        screen.draw.text(message, center=(400, HEIGHT - 20), fontsize=34,
                         color="white", owidth=1.5, ocolor="black")

    if game_state == "win":
        draw_center_box("YOU WIN!", "lime", [
            "Score: " + str(score),
            "Best: " + str(high_score),
            "SPACE to play again",
        ])
    elif game_state == "over":
        draw_center_box("GAME OVER", "red", [
            "Score: " + str(score),
            "Best: " + str(high_score),
            "SPACE to try again",
        ])


high_score = load_high_score()
load_level(0)
pgzrun.go()


# ==========================================================
#  🏆 تحديات المشروع النهائي (اختار 2 على الأقل!):
#  ⭐     ارسم صور جديدة للاعب والحارس (بنفس الأسماء) 🎨
#  ⭐     صمّم مستوى رابع بنفسك وضيفه في LEVELS
#         (لازم 20 حرف في كل سطر و 15 سطر!)
#  ⭐⭐   ضيف "قلب" ♥ في الخريطة (حرف h) بيرجّع حياة.
#  ⭐⭐   ضيف تايمر لكل مستوى: كل ما تخلص أسرع تاخد بونص أكبر.
#  ⭐⭐   خلّي الحراس يسرعوا في كل مستوى (غيّر 0.35 حسب level).
#  ⭐⭐⭐ حارس ذكي (حرف S) بيطارد اللاعب زي عدو سيشن 5 — بس خانة خانة.
#  ⭐⭐⭐ مفتاح 🔑 (حرف k) لازم تاخده الأول علشان الباب يفتح.
# ==========================================================
