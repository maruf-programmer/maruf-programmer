import random
import chess
from PIL import Image, ImageDraw, ImageFont

# Overall dimensions
WIDTH = 980
HEIGHT = 560

# Colors
BG_COLOR = (24, 22, 20)
PANEL_BG = (38, 34, 30)
PANEL_BORDER = (90, 74, 58)
WHITE_ACCENT = (240, 217, 181)
BLACK_ACCENT = (130, 195, 130)
TEXT_COLOR = (245, 235, 220)
MUTED_TEXT = (175, 160, 140)
LAST_MOVE_COLOR = (250, 200, 75)
GOLD = (245, 195, 66)
GOLD_DARK = (186, 136, 28)
GOLD_LIGHT = (255, 232, 140)
WIN_GREEN = (90, 205, 120)
LOSE_RED = (230, 95, 85)

# Board colors
LIGHT_SQ = (240, 217, 181)
DARK_SQ = (181, 136, 99)
HIGHLIGHT_LIGHT = (247, 236, 116)
HIGHLIGHT_DARK = (218, 195, 74)

# Board layout
SQ_SIZE = 60
BOARD_PX = SQ_SIZE * 8  # 480x480
BOARD_X = WIDTH - BOARD_PX - 26
BOARD_Y = 30

# Left 2 columns layout
COL_GAP = 16
COL_W = 198
COL1_X = 24
COL2_X = COL1_X + COL_W + COL_GAP

UNICODE_PIECES = {
    'P': '♙', 'N': '♘', 'B': '♗', 'R': '♖', 'Q': '♕', 'K': '♔',
    'p': '♟', 'n': '♞', 'b': '♝', 'r': '♜', 'q': '♛', 'k': '♚'
}

PIECE_NAMES_EN = {
    chess.PAWN: "Pawn",
    chess.KNIGHT: "Knight",
    chess.BISHOP: "Bishop",
    chess.ROOK: "Rook",
    chess.QUEEN: "Queen",
    chess.KING: "King",
}

PIECE_VALUES = {
    chess.PAWN: 1,
    chess.KNIGHT: 3,
    chess.BISHOP: 3,
    chess.ROOK: 5,
    chess.QUEEN: 9,
    chess.KING: 0,
}

COUNTRIES = [
    ("Uzbekistan", "UZ"),
    ("Germany", "DE"),
    ("Turkey", "TR"),
    ("USA", "US"),
    ("Japan", "JP"),
    ("France", "FR"),
    ("Italy", "IT"),
    ("Spain", "ES"),
    ("Kazakhstan", "KZ"),
    ("Russia", "RU"),
    ("Brazil", "BR"),
    ("South Korea", "KR"),
]


def load_font(size, bold=False):
    paths = [
        "C:/Windows/Fonts/seguisym.ttf",
        "C:/Windows/Fonts/arialbd.ttf" if bold else "C:/Windows/Fonts/arial.ttf",
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if bold else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
    ]
    for p in paths:
        try:
            return ImageFont.truetype(p, size)
        except Exception:
            pass
    return ImageFont.load_default()


FONT_PIECE = load_font(44)
FONT_COORD = load_font(14, bold=True)
FONT_TITLE = load_font(16, bold=True)
FONT_COUNTRY = load_font(17, bold=True)
FONT_TEXT = load_font(14)
FONT_SMALL = load_font(12, bold=True)
FONT_WIN_BIG = load_font(34, bold=True)
FONT_WIN_SUB = load_font(22, bold=True)
FONT_WIN_RES = load_font(18, bold=True)


def draw_flag(draw, x, y, w, h, code):
    draw.rectangle([x, y, x + w, y + h], fill=(200, 200, 200), outline=(120, 120, 120), width=1)
    if code == "UZ":
        t = h // 3
        draw.rectangle([x, y, x + w, y + t], fill=(0, 153, 181))
        draw.rectangle([x, y + t, x + w, y + 2 * t], fill=(255, 255, 255))
        draw.rectangle([x, y + 2 * t, x + w, y + h], fill=(30, 181, 58))
        draw.line([x, y + t, x + w, y + t], fill=(206, 17, 38), width=2)
        draw.line([x, y + 2 * t, x + w, y + 2 * t], fill=(206, 17, 38), width=2)
    elif code == "DE":
        t = h // 3
        draw.rectangle([x, y, x + w, y + t], fill=(0, 0, 0))
        draw.rectangle([x, y + t, x + w, y + 2 * t], fill=(221, 0, 0))
        draw.rectangle([x, y + 2 * t, x + w, y + h], fill=(255, 206, 0))
    elif code == "FR":
        t = w // 3
        draw.rectangle([x, y, x + t, y + h], fill=(0, 35, 149))
        draw.rectangle([x + t, y, x + 2 * t, y + h], fill=(255, 255, 255))
        draw.rectangle([x + 2 * t, y, x + w, y + h], fill=(237, 41, 57))
    elif code == "IT":
        t = w // 3
        draw.rectangle([x, y, x + t, y + h], fill=(0, 146, 70))
        draw.rectangle([x + t, y, x + 2 * t, y + h], fill=(255, 255, 255))
        draw.rectangle([x + 2 * t, y, x + w, y + h], fill=(206, 43, 55))
    elif code == "RU":
        t = h // 3
        draw.rectangle([x, y, x + w, y + t], fill=(255, 255, 255))
        draw.rectangle([x, y + t, x + w, y + 2 * t], fill=(0, 57, 166))
        draw.rectangle([x, y + 2 * t, x + w, y + h], fill=(213, 43, 30))
    elif code == "TR":
        draw.rectangle([x, y, x + w, y + h], fill=(227, 10, 23))
        cx, cy = x + w // 3, y + h // 2
        r = h // 4
        draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(255, 255, 255))
        draw.ellipse([cx - r + 4, cy - r + 2, cx + r + 2, cy + r - 2], fill=(227, 10, 23))
    elif code == "JP":
        draw.rectangle([x, y, x + w, y + h], fill=(255, 255, 255))
        r = h // 3
        cx, cy = x + w // 2, y + h // 2
        draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(188, 0, 45))
    elif code == "ES":
        t = h // 4
        draw.rectangle([x, y, x + w, y + t], fill=(170, 21, 27))
        draw.rectangle([x, y + t, x + w, y + 3 * t], fill=(241, 191, 0))
        draw.rectangle([x, y + 3 * t, x + w, y + h], fill=(170, 21, 27))
    elif code == "KZ":
        draw.rectangle([x, y, x + w, y + h], fill=(0, 175, 202))
        cx, cy = x + w // 2, y + h // 2
        r = h // 4
        draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(254, 197, 12))
    elif code == "BR":
        draw.rectangle([x, y, x + w, y + h], fill=(0, 156, 59))
        draw.polygon([(x + w // 2, y + 3), (x + w - 4, y + h // 2), (x + w // 2, y + h - 3), (x + 4, y + h // 2)], fill=(255, 223, 0))
        r = h // 5
        cx, cy = x + w // 2, y + h // 2
        draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(0, 39, 118))
    elif code == "KR":
        draw.rectangle([x, y, x + w, y + h], fill=(255, 255, 255))
        r = h // 3
        cx, cy = x + w // 2, y + h // 2
        draw.pieslice([cx - r, cy - r, cx + r, cy + r], 180, 360, fill=(205, 46, 58))
        draw.pieslice([cx - r, cy - r, cx + r, cy + r], 0, 180, fill=(0, 71, 160))
    else:  # US
        draw.rectangle([x, y, x + w, y + h], fill=(255, 255, 255))
        for i in range(0, 7, 2):
            sy = y + int(i * h / 7)
            draw.rectangle([x, sy, x + w, sy + h // 7 + 1], fill=(178, 34, 52))
        draw.rectangle([x, y, x + w // 2, y + h // 2], fill=(60, 59, 110))


def draw_big_trophy(draw, cx, top_y):
    """Draw a large golden trophy in the center."""
    draw.arc([cx - 125, top_y + 25, cx - 55, top_y + 115], 90, 270, fill=GOLD, width=10)
    draw.arc([cx + 55, top_y + 25, cx + 125, top_y + 115], 270, 90, fill=GOLD, width=10)
    cup_pts = [
        (cx - 88, top_y + 10),
        (cx + 88, top_y + 10),
        (cx + 68, top_y + 135),
        (cx + 22, top_y + 170),
        (cx - 22, top_y + 170),
        (cx - 68, top_y + 135),
    ]
    draw.polygon(cup_pts, fill=GOLD, outline=GOLD_DARK)
    draw.rounded_rectangle([cx - 96, top_y, cx + 96, top_y + 22], radius=8, fill=GOLD_LIGHT, outline=GOLD_DARK, width=2)
    draw.rectangle([cx - 18, top_y + 170, cx + 18, top_y + 218], fill=GOLD_DARK)
    draw.rounded_rectangle([cx - 58, top_y + 212, cx + 58, top_y + 234], radius=6, fill=GOLD, outline=GOLD_DARK, width=2)
    draw.rounded_rectangle([cx - 78, top_y + 232, cx + 78, top_y + 260], radius=6, fill=(75, 55, 35), outline=GOLD, width=3)


def draw_confetti(draw):
    colors = [GOLD_LIGHT, (255, 110, 95), (95, 210, 140), (105, 185, 255), (255, 255, 255)]
    for _ in range(45):
        px = random.randint(40, WIDTH - 40)
        py = random.randint(25, HEIGHT - 25)
        r = random.randint(3, 7)
        c = random.choice(colors)
        if random.random() > 0.45:
            draw.ellipse([px - r, py - r, px + r, py + r], fill=c)
        else:
            draw.rectangle([px - r, py - r, px + r, py + r], fill=c)


def calculate_material(board):
    w_score, b_score = 0, 0
    for sq, piece in board.piece_map().items():
        val = PIECE_VALUES[piece.piece_type]
        if piece.color == chess.WHITE:
            w_score += val
        else:
            b_score += val
    return w_score, b_score


def format_move_short(board_before, move):
    piece = board_before.piece_at(move.from_square)
    name = PIECE_NAMES_EN.get(piece.piece_type, "Piece") if piece else "Piece"
    f_sq = chess.square_name(move.from_square)
    t_sq = chess.square_name(move.to_square)

    if board_before.is_castling(move):
        action = "Castling"
    elif board_before.is_capture(move):
        action = f"{name} {f_sq}×{t_sq}"
    else:
        action = f"{name} {f_sq}→{t_sq}"

    temp = board_before.copy()
    temp.push(move)
    if temp.is_checkmate():
        action += " MATE!"
    elif temp.is_check():
        action += " +"

    return f"{board_before.fullmove_number}. {action}"


def draw_country_column(draw, x, country, side_label, accent, moves, is_last_turn):
    name, code = country

    card_top = 30
    card_h = 92
    draw.rounded_rectangle([x, card_top, x + COL_W, card_top + card_h], radius=10, fill=PANEL_BG, outline=accent, width=2)
    draw.text((x + 12, card_top + 10), side_label, font=FONT_SMALL, fill=accent)
    draw_flag(draw, x + 12, card_top + 34, 34, 22, code)
    draw.text((x + 54, card_top + 35), name, font=FONT_COUNTRY, fill=TEXT_COLOR)
    if is_last_turn:
        draw.text((x + 12, card_top + 66), "● Current move", font=FONT_SMALL, fill=LAST_MOVE_COLOR)

    box_top = card_top + card_h + 18
    box_bottom = BOARD_Y + BOARD_PX
    draw.rounded_rectangle([x, box_top, x + COL_W, box_bottom], radius=10, fill=PANEL_BG, outline=PANEL_BORDER, width=2)
    draw.text((x + 12, box_top + 12), "Move History", font=FONT_TITLE, fill=accent)
    draw.line([x + 12, box_top + 38, x + COL_W - 12, box_top + 38], fill=PANEL_BORDER, width=1)

    if not moves:
        draw.text((x + 12, box_top + 52), "No moves yet...", font=FONT_TEXT, fill=MUTED_TEXT)
    else:
        recent = moves[-12:]
        y_pos = box_top + 50
        for idx, m_text in enumerate(recent):
            is_newest = (idx == len(recent) - 1) and is_last_turn
            color = LAST_MOVE_COLOR if is_newest else TEXT_COLOR
            prefix = "▸ " if is_newest else "  "
            draw.text((x + 10, y_pos), prefix + m_text, font=FONT_TEXT, fill=color)
            y_pos += 25


def draw_frame(board, white_country, black_country, white_moves, black_moves, match_no=1, last_move=None, last_side=None):
    img = Image.new("RGB", (WIDTH, HEIGHT), BG_COLOR)
    draw = ImageDraw.Draw(img)

    draw_country_column(draw, COL1_X, white_country, f"WHITE • MATCH {match_no}", WHITE_ACCENT, white_moves, last_side == chess.WHITE)
    draw_country_column(draw, COL2_X, black_country, f"BLACK • MATCH {match_no}", BLACK_ACCENT, black_moves, last_side == chess.BLACK)

    draw.rectangle([BOARD_X - 4, BOARD_Y - 4, BOARD_X + BOARD_PX + 4, BOARD_Y + BOARD_PX + 4], outline=PANEL_BORDER, width=3)

    files = "abcdefgh"
    for i in range(8):
        fx = BOARD_X + i * SQ_SIZE + SQ_SIZE // 2
        draw.text((fx, BOARD_Y + BOARD_PX + 16), files[i], font=FONT_COORD, fill=MUTED_TEXT, anchor="mm")
        ry = BOARD_Y + i * SQ_SIZE + SQ_SIZE // 2
        draw.text((BOARD_X - 18, ry), str(8 - i), font=FONT_COORD, fill=MUTED_TEXT, anchor="mm")

    for rank in range(8):
        for file in range(8):
            square = chess.square(file, 7 - rank)
            is_light = (rank + file) % 2 == 0
            if last_move and (square == last_move.from_square or square == last_move.to_square):
                color = HIGHLIGHT_LIGHT if is_light else HIGHLIGHT_DARK
            else:
                color = LIGHT_SQ if is_light else DARK_SQ

            x0 = BOARD_X + file * SQ_SIZE
            y0 = BOARD_Y + rank * SQ_SIZE
            draw.rectangle([x0, y0, x0 + SQ_SIZE, y0 + SQ_SIZE], fill=color)

            piece = board.piece_at(square)
            if piece:
                symbol = UNICODE_PIECES[piece.symbol()]
                fill_color = (255, 255, 255) if piece.color == chess.WHITE else (22, 22, 22)
                stroke_color = (0, 0, 0) if piece.color == chess.WHITE else (240, 240, 240)
                bbox = draw.textbbox((0, 0), symbol, font=FONT_PIECE)
                w, h = bbox[2] - bbox[0], bbox[3] - bbox[1]
                tx = x0 + (SQ_SIZE - w) / 2 - bbox[0]
                ty = y0 + (SQ_SIZE - h) / 2 - bbox[1]
                draw.text((tx, ty), symbol, font=FONT_PIECE, fill=fill_color, stroke_width=1, stroke_fill=stroke_color)

    return img


def draw_winner_screen(white_country, black_country, winner_side, reason, w_score, b_score, next_opponent=None):
    """End screen with golden trophy, winner flag, and match result."""
    img = Image.new("RGB", (WIDTH, HEIGHT), (20, 17, 15))
    draw = ImageDraw.Draw(img)

    draw_confetti(draw)

    cx = WIDTH // 2
    draw_big_trophy(draw, cx, 78)

    title = "GAME OVER — WINNER!" if winner_side is not None else "GAME OVER — DRAW!"
    draw.text((cx, 44), title, font=FONT_WIN_BIG, fill=GOLD_LIGHT, anchor="mm")

    if winner_side == chess.WHITE:
        win_c, lose_c = white_country, black_country
        win_s, lose_s = w_score, b_score
    elif winner_side == chess.BLACK:
        win_c, lose_c = black_country, white_country
        win_s, lose_s = b_score, w_score
    else:
        win_c, lose_c = white_country, black_country
        win_s, lose_s = w_score, b_score

    flag_w, flag_h = 156, 102
    draw.rounded_rectangle([cx - flag_w // 2 - 8, 128 - 8, cx + flag_w // 2 + 8, 128 + flag_h + 8], radius=12, fill=(32, 26, 20), outline=GOLD, width=4)
    draw_flag(draw, cx - flag_w // 2, 128, flag_w, flag_h, win_c[1])

    center_name = f"★ {win_c[0].upper()} ★" if winner_side is not None else "DRAW"
    draw.text((cx, 378), center_name, font=FONT_WIN_BIG, fill=TEXT_COLOR, anchor="mm")
    sub_text = reason if not next_opponent else f"{reason}  |  Next: {win_c[0]} vs {next_opponent[0]}"
    draw.text((cx, 412), sub_text, font=FONT_WIN_SUB, fill=GOLD, anchor="mm")

    bar_y = 448
    bar_h = 78
    draw.rounded_rectangle([60, bar_y, WIDTH - 60, bar_y + bar_h], radius=12, fill=PANEL_BG, outline=GOLD_DARK, width=2)

    draw_flag(draw, 86, bar_y + 23, 46, 32, win_c[1])
    w_label = "WINNER" if winner_side is not None else "DRAW"
    draw.text((146, bar_y + 22), f"{win_c[0]} — {w_label}", font=FONT_WIN_RES, fill=WIN_GREEN)
    draw.text((146, bar_y + 48), f"Material: {win_s}", font=FONT_TEXT, fill=MUTED_TEXT)

    draw.line([cx, bar_y + 14, cx, bar_y + bar_h - 14], fill=PANEL_BORDER, width=2)

    draw_flag(draw, cx + 26, bar_y + 23, 46, 32, lose_c[1])
    l_label = "LOSER" if winner_side is not None else "DRAW"
    l_color = LOSE_RED if winner_side is not None else MUTED_TEXT
    draw.text((cx + 86, bar_y + 22), f"{lose_c[0]} — {l_label}", font=FONT_WIN_RES, fill=l_color)
    draw.text((cx + 86, bar_y + 48), f"Material: {lose_s}", font=FONT_TEXT, fill=MUTED_TEXT)

    return img


# ============================================================
# TOURNAMENT MODE: Winner stays on, loser is replaced!
# ============================================================
frames = []
matches_count = 4  # Number of consecutive matches in one GIF

pool = COUNTRIES.copy()
random.shuffle(pool)

white_country = pool.pop(0)
black_country = pool.pop(0)

for match_no in range(1, matches_count + 1):
    board = chess.Board()
    white_moves = []
    black_moves = []

    frames.append(draw_frame(board, white_country, black_country, white_moves, black_moves, match_no))

    # 20 moves per match to keep GIF size lightweight
    for _ in range(20):
        if board.is_game_over():
            break
        turn_side = board.turn
        move = random.choice(list(board.legal_moves))
        move_text = format_move_short(board, move)
        board.push(move)

        if turn_side == chess.WHITE:
            white_moves.append(move_text)
        else:
            black_moves.append(move_text)

        frames.append(draw_frame(board, white_country, black_country, white_moves, black_moves, match_no, move, turn_side))

    w_score, b_score = calculate_material(board)
    if board.is_checkmate():
        winner_side = not board.turn
        reason = "Victory by Checkmate!"
    elif w_score > b_score:
        winner_side = chess.WHITE
        reason = f"Material advantage ({w_score} : {b_score})"
    elif b_score > w_score:
        winner_side = chess.BLACK
        reason = f"Material advantage ({b_score} : {w_score})"
    else:
        winner_side = None
        reason = f"Equal material ({w_score} : {b_score})"

    # Pick next challenger from the pool
    if not pool:
        pool = [c for c in COUNTRIES if c not in (white_country, black_country)]
        random.shuffle(pool)
    next_country = pool.pop(0)

    # Hold trophy & winner screen for 2 frames (3 seconds)
    for _ in range(2):
        frames.append(
            draw_winner_screen(
                white_country,
                black_country,
                winner_side,
                reason,
                w_score,
                b_score,
                next_opponent=next_country if match_no < matches_count else None,
            )
        )

    # Winner stays on, loser is replaced by next challenger
    if winner_side == chess.WHITE:
        black_country = next_country
    elif winner_side == chess.BLACK:
        white_country = next_country
    else:
        black_country = next_country

frames[0].save(
    "chess.gif",
    save_all=True,
    append_images=frames[1:],
    duration=1500,  # 1.5s per move
    loop=0          # Loop forever
)
print(f"Done! Generated chess.gif with {matches_count} consecutive winner-stays matches.")
