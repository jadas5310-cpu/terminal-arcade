#!/usr/bin/env python3
import argparse
import curses
import random
import string
import time

CHARS = string.ascii_letters + string.digits + "@#$%&*+-=<>?"

def run_matrix(stdscr, duration: int | None):
    curses.curs_set(0)
    stdscr.nodelay(True)
    stdscr.timeout(50)  # ~20 FPS animation speed

    curses.start_color()
    curses.use_default_colors()
    curses.init_pair(1, curses.COLOR_GREEN, -1)   # Standard green trail
    curses.init_pair(2, curses.COLOR_WHITE, -1)   # Bright white leading drop

    height, width = stdscr.getmaxyx()
    # Track the current Y row for each column (negative values stagger the start)
    drops = [random.randint(-height, 0) for _ in range(width)]
    start_time = time.monotonic()

    while True:
        # Check if the optional countdown timer has expired
        elapsed = time.monotonic() - start_time
        if duration is not None and elapsed >= duration:
            break

        if stdscr.getch() == ord("q"):
            break

        # Handle terminal window resizing smoothly
        new_h, new_w = stdscr.getmaxyx()
        if (new_h, new_w) != (height, width):
            height, width = new_h, new_w
            stdscr.clear()
            drops = [random.randint(-height, 0) for _ in range(width)]

        for x in range(width - 1):
            y = drops[x]

            # Draw bright white head of the raindrop
            if 0 <= y < height:
                char = random.choice(CHARS)
                try:
                    stdscr.addstr(y, x, char, curses.color_pair(2) | curses.A_BOLD)
                except curses.error:
                    pass

            # Turn the previous character into glowing green
            if 0 <= y - 1 < height:
                char = random.choice(CHARS)
                try:
                    stdscr.addstr(y - 1, x, char, curses.color_pair(1))
                except curses.error:
                    pass

            # Erase the tail 10–16 rows behind the head
            tail_y = y - random.randint(10, 16)
            if 0 <= tail_y < height:
                try:
                    stdscr.addstr(tail_y, x, " ")
                except curses.error:
                    pass

            drops[x] += 1
            if drops[x] - 16 > height and random.random() > 0.95:
                drops[x] = random.randint(-10, 0)

        # Show a subtle status bar in the top-left if a timer is active
        if duration is not None:
            remaining = max(0, int(duration - elapsed))
            hud = f" MATRIX RAIN | {remaining}s left | 'q' to quit "
            try:
                stdscr.addstr(0, 1, hud[: width - 2], curses.color_pair(1) | curses.A_REVERSE)
            except curses.error:
                pass

        stdscr.refresh()

def main():
    parser = argparse.ArgumentParser(description="Matrix Digital Rain terminal screensaver.")
    parser.add_argument(
        "-d", "--duration",
        type=int,
        default=None,
        help="Run time in seconds (e.g., 30 or 300). Omit to run indefinitely until 'q' is pressed.",
    )
    args = parser.parse_args()
    curses.wrapper(run_matrix, args.duration)

if __name__ == "__main__":
    main()

