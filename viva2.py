import os
import sys
import time
import shutil

# تفعيل الألوان والترميز في التارمينال
if os.name == "nt":
    os.system("")
try:
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:
    pass

# ألوان العلم الجزائري
WHITE = "\033[38;5;231m"
GREEN = "\033[38;5;46m"
RED   = "\033[38;5;196m"
BOLD  = "\033[1m"
RESET = "\033[0m"

HIDE_CURSOR = "\033[?25l"
SHOW_CURSOR = "\033[?25h"
CLEAR = "\033[2J\033[H"

# ==========================================
# مصفوفات البكسلات
# ==========================================

FONT_NUMS = {
    "1": [
        "0001000",
        "0011000",
        "0111000",
        "1001000",
        "0001000",
        "0001000",
        "0001000",
        "0001000",
        "0001000",
        "0001000",
        "0001000",
        "0111110",
    ],
    "2": [
        "0011100",
        "0100010",
        "1000001",
        "0000001",
        "0000010",
        "0000100",
        "0001000",
        "0010000",
        "0100000",
        "1000000",
        "1000000",
        "1111111",
    ],
    "3": [
        "0011100",
        "0100010",
        "1000001",
        "0000001",
        "0000010",
        "0011100",
        "0000010",
        "0000001",
        "0000001",
        "1000001",
        "0100010",
        "0011100",
    ],
}

FONT_LETTERS = {
    "V": [
        "10001",
        "10001",
        "10001",
        "10001",
        "10001",
        "10001",
        "01010",
        "01010",
        "00100",
        "00000",
    ],
    "I": [
        "11111",
        "00100",
        "00100",
        "00100",
        "00100",
        "00100",
        "00100",
        "00100",
        "00100",
        "11111",
    ],
    "A": [
        "00100",
        "01010",
        "01010",
        "10001",
        "10001",
        "11111",
        "10001",
        "10001",
        "10001",
        "10001",
    ],
    "L": [
        "10000",
        "10000",
        "10000",
        "10000",
        "10000",
        "10000",
        "10000",
        "10000",
        "10000",
        "11111",
    ],
    "'": [
        "00100",
        "00100",
        "00100",
        "00000",
        "00000",
        "00000",
        "00000",
        "00000",
        "00000",
        "00000",
    ],
    "G": [
        "01111",
        "10000",
        "10000",
        "10000",
        "10011",
        "10001",
        "10001",
        "10001",
        "10001",
        "01111",
    ],
    "E": [
        "11111",
        "10000",
        "10000",
        "10000",
        "11110",
        "10000",
        "10000",
        "10000",
        "10000",
        "11111",
    ],
    "R": [
        "11110",
        "10001",
        "10001",
        "10001",
        "11110",
        "10100",
        "10010",
        "10001",
        "10001",
        "10001",
    ],
    "!": [
        "00100",
        "00100",
        "00100",
        "00100",
        "00100",
        "00100",
        "00100",
        "00000",
        "00100",
        "00100",
    ],
    "*": [
        "00000",
        "10101",
        "01110",
        "11111",
        "01110",
        "10101",
        "00000",
        "00000",
        "00000",
        "00000",
    ],
}


def matrix_to_half_blocks(matrix):
    lines = []
    height = len(matrix)
    if height % 2 != 0:
        matrix = list(matrix) + ["0" * len(matrix[0])]

    for y in range(0, height, 2):
        row_top = matrix[y]
        row_bot = matrix[y + 1]
        line = []
        for x in range(len(row_top)):
            t = row_top[x] == "1"
            b = row_bot[x] == "1"
            if t and b:
                line.append("█")
            elif t and not b:
                line.append("▀")
            elif not t and b:
                line.append("▄")
            else:
                line.append(" ")
        lines.append("".join(line))
    return lines


def combine_horizontal(parts, gap=1):
    max_h = max(len(p) for p in parts)
    out = []
    for i in range(max_h):
        row_parts = []
        for p in parts:
            if i < len(p):
                row_parts.append(p[i])
            else:
                row_parts.append("0" * len(p[0]))
        out.append(("0" * gap).join(row_parts))
    return out


def string_to_matrix(text, font):
    chars = [font[ch] for ch in text if ch in font]
    return combine_horizontal(chars, gap=1)


def build_centered_frame(blocks, term_w, term_h, gap_lines=1):
    total_lines = sum(len(b[0]) for b in blocks) + gap_lines * (len(blocks) - 1)
    top_pad = max(0, (term_h - total_lines) // 2)

    output = [""] * top_pad
    for idx, (lines, color) in enumerate(blocks):
        max_w = len(lines[0])
        pad = max(0, (term_w - max_w) // 2)
        for line in lines:
            output.append(f"{' ' * pad}{color}{BOLD}{line}{RESET}")
        if idx < len(blocks) - 1:
            output.extend([""] * gap_lines)
    return output


def draw_frame(frame_lines, term_h):
    if len(frame_lines) < term_h:
        frame_lines.extend([""] * (term_h - len(frame_lines)))
    sys.stdout.write(CLEAR + "\n".join(frame_lines[:term_h]))
    sys.stdout.flush()


def main():
    b_1 = (matrix_to_half_blocks(FONT_NUMS["1"]), WHITE)
    b_2 = (matrix_to_half_blocks(FONT_NUMS["2"]), GREEN)
    b_3 = (matrix_to_half_blocks(FONT_NUMS["3"]), RED)

    b_viva = (matrix_to_half_blocks(string_to_matrix("VIVA", FONT_LETTERS)), GREEN)
    b_alg = (matrix_to_half_blocks(string_to_matrix("L'ALGERIE!", FONT_LETTERS)), WHITE)

    stars_lines = matrix_to_half_blocks(string_to_matrix("***", FONT_LETTERS))
    while len(stars_lines) > 1 and stars_lines[-1].strip() == "":
        stars_lines.pop()
    b_stars = (stars_lines, RED)

    # دورة مدتها 4 ثوانٍ:
    # 0.0 - 1.0 : الرقم 1
    # 1.0 - 2.0 : الرقم 2
    # 2.0 - 3.0 : الرقم 3
    # 3.0 - 4.0 : VIVA + L'ALGERIE! + ***
    timeline = [
        (0.0, [b_1]),
        (1.0, [b_2]),
        (2.0, [b_3]),
        (3.0, [b_viva, b_alg, b_stars]),
    ]
    cycle_duration = 4.0

    sys.stdout.write(HIDE_CURSOR + CLEAR)
    start_time = time.monotonic()
    current_phase = -1

    try:
        while True:
            # الوقت داخل الدورة الحالية (يعود إلى 0 كل 4 ثوانٍ)
            elapsed = (time.monotonic() - start_time) % cycle_duration

            phase = 0
            for i in range(len(timeline)):
                if elapsed >= timeline[i][0]:
                    phase = i
                else:
                    break

            if phase != current_phase:
                current_phase = phase
                term_w, term_h = shutil.get_terminal_size((80, 24))
                blocks = timeline[phase][1]
                frame = build_centered_frame(blocks, term_w, term_h, gap_lines=1)
                draw_frame(frame, term_h)

            time.sleep(0.02)

    except KeyboardInterrupt:
        sys.stdout.write(RESET + SHOW_CURSOR + "\n")
        sys.stdout.flush()


if __name__ == "__main__":
    main()
