#!/usr/bin/env python3
"""Terminal snake-like game (no browser needed).

Run:
    python3 snake_like_game.py
"""

from __future__ import annotations

import curses
import random
import time
from dataclasses import dataclass


BOARD_W = 30
BOARD_H = 18
TICK_SECONDS = 0.1


@dataclass(frozen=True)
class Point:
    x: int
    y: int


DIRECTIONS = {
    curses.KEY_UP: Point(0, -1),
    curses.KEY_DOWN: Point(0, 1),
    curses.KEY_LEFT: Point(-1, 0),
    curses.KEY_RIGHT: Point(1, 0),
    ord("w"): Point(0, -1),
    ord("s"): Point(0, 1),
    ord("a"): Point(-1, 0),
    ord("d"): Point(1, 0),
}


def add_point(a: Point, b: Point) -> Point:
    return Point(a.x + b.x, a.y + b.y)


def opposite(a: Point, b: Point) -> bool:
    return a.x == -b.x and a.y == -b.y


def random_food(snake: list[Point]) -> Point:
    occupied = set(snake)
    while True:
        p = Point(random.randint(1, BOARD_W), random.randint(1, BOARD_H))
        if p not in occupied:
            return p


def draw_border(stdscr: curses.window) -> None:
    stdscr.addstr(1, 1, "+" + "-" * BOARD_W + "+")
    for y in range(BOARD_H):
        stdscr.addstr(2 + y, 1, "|")
        stdscr.addstr(2 + y, 2 + BOARD_W, "|")
    stdscr.addstr(2 + BOARD_H, 1, "+" + "-" * BOARD_W + "+")


def draw(stdscr: curses.window, snake: list[Point], food: Point, score: int, best: int, game_over: bool) -> None:
    stdscr.clear()
    stdscr.addstr(0, 1, f"Snake (Terminal)  Score: {score}  Best: {best}  [WASD/方向键] [Q退出]")
    draw_border(stdscr)

    for i, seg in enumerate(snake):
        ch = "@" if i == 0 else "o"
        stdscr.addstr(1 + seg.y, 1 + seg.x, ch)

    stdscr.addstr(1 + food.y, 1 + food.x, "*")

    if game_over:
        msg = "游戏结束! 按 R 重开，按 Q 退出"
        stdscr.addstr(4 + BOARD_H // 2, max(2, (BOARD_W + 2 - len(msg)) // 2), msg)

    stdscr.refresh()


def run(stdscr: curses.window) -> None:
    curses.curs_set(0)
    stdscr.nodelay(True)
    stdscr.keypad(True)

    best = 0

    while True:
        snake = [Point(8, 8), Point(7, 8), Point(6, 8)]
        direction = Point(1, 0)
        next_direction = direction
        food = random_food(snake)
        score = 0
        game_over = False

        while True:
            draw(stdscr, snake, food, score, best, game_over)

            end = time.time() + TICK_SECONDS
            while time.time() < end:
                key = stdscr.getch()
                if key == -1:
                    time.sleep(0.01)
                    continue

                key = ord(chr(key).lower()) if 0 <= key < 256 else key

                if key == ord("q"):
                    return

                if game_over and key == ord("r"):
                    break

                if not game_over and key in DIRECTIONS:
                    d = DIRECTIONS[key]
                    if not opposite(d, direction):
                        next_direction = d
            else:
                if game_over:
                    continue

                direction = next_direction
                new_head = add_point(snake[0], direction)

                hit_wall = not (1 <= new_head.x <= BOARD_W and 1 <= new_head.y <= BOARD_H)
                hit_self = new_head in snake

                if hit_wall or hit_self:
                    game_over = True
                    if score > best:
                        best = score
                    continue

                snake.insert(0, new_head)

                if new_head == food:
                    score += 10
                    food = random_food(snake)
                else:
                    snake.pop()
                continue

            break


if __name__ == "__main__":
    curses.wrapper(run)
