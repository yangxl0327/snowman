# -*- coding: utf-8 -*-
"""
电子雪人 · 初雪
================

一个用 Python 标准库 turtle 绘制的“电子雪人”动画：

  * 深蓝色的夜空，点缀着星星和一弯月亮
  * 一片白色的雪地
  * 一个戴着帽子、围着红围巾、长着胡萝卜鼻子的雪人
  * 漫天飘落的雪花（循环动画）

运行方式
--------
    python snowman.py

可选参数
--------
    python snowman.py --frames 60
        只运行 60 帧后自动退出（用于自动化测试 / 冒烟测试）。

依赖
----
    仅使用 Python 标准库（turtle、random、sys），无需安装任何第三方包。
"""

import random
import sys
import turtle


# 可配置参数
SCREEN_WIDTH = 900
SCREEN_HEIGHT = 700
BG_COLOR = "#0d1b2a"        # 夜空背景色（深蓝黑）
SNOW_GROUND_Y = -280        # 雪地（地面）的高度
FLAKE_COUNT = 70            # 雪花数量
FLAKE_COLOR = "#ffffff"
TITLE_FONT = ("Microsoft YaHei", 26, "bold")
SUB_FONT = ("Microsoft YaHei", 14, "normal")


def parse_frames_arg():
    """解析命令行参数 --frames N，返回需要运行的帧数；未指定时返回 None。"""
    args = sys.argv[1:]
    if "--frames" in args:
        idx = args.index("--frames")
        if idx + 1 < len(args):
            try:
                return int(args[idx + 1])
            except ValueError:
                pass
    return None


def draw_sky(pen):
    """绘制夜空背景 + 月亮 + 星星。"""
    pen.speed(0)
    pen.hideturtle()
    pen.penup()

    # 月亮
    pen.goto(300, 240)
    pen.dot(70, "#f7f1c8")

    # 星星（固定种子，保证每次运行星空一致）
    rng = random.Random(20251207)
    for _ in range(60):
        x = rng.randint(-SCREEN_WIDTH // 2 + 20, SCREEN_WIDTH // 2 - 20)
        y = rng.randint(60, SCREEN_HEIGHT // 2 - 20)
        pen.goto(x, y)
        size = rng.choice([1, 1, 1, 2, 2])
        pen.dot(size, "#ffffff")


def draw_ground(pen):
    """绘制白色雪地。"""
    pen.speed(0)
    pen.hideturtle()
    pen.penup()
    pen.goto(-SCREEN_WIDTH // 2, SNOW_GROUND_Y)
    pen.pendown()
    pen.pencolor("#e8f0f8")
    pen.fillcolor("#e8f0f8")
    pen.begin_fill()
    pen.forward(SCREEN_WIDTH)
    pen.right(90)
    pen.forward(abs(SNOW_GROUND_Y) + SCREEN_HEIGHT // 2 + 10)
    pen.right(90)
    pen.forward(SCREEN_WIDTH)
    pen.right(90)
    pen.forward(abs(SNOW_GROUND_Y) + SCREEN_HEIGHT // 2 + 10)
    pen.right(90)
    pen.end_fill()


def draw_snowball(pen, x, y, radius, fill_color):
    """在圆心 (x, y) 处画一个实心圆（雪人身体的一部分）。"""
    pen.penup()
    pen.goto(x, y - radius)
    pen.pendown()
    pen.pencolor(fill_color)
    pen.fillcolor(fill_color)
    pen.begin_fill()
    pen.circle(radius)
    pen.end_fill()


def draw_snowman(pen):
    """在屏幕中央绘制一个雪人。"""
    pen.speed(0)
    pen.hideturtle()

    body_color = "#fbfdff"
    shadow_color = "#dfe9f2"
    draw_snowball(pen, 0, -150, 100, body_color)   # 底部大圆
    draw_snowball(pen, 0, -20, 68, body_color)     # 中间圆
    draw_snowball(pen, 0, 85, 50, body_color)      # 头部

    # 身体下缘的淡蓝阴影，增加立体感
    pen.penup()
    pen.goto(-85, -240)
    pen.pendown()
    pen.pencolor(shadow_color)
    pen.fillcolor(shadow_color)
    pen.begin_fill()
    pen.circle(90)
    pen.end_fill()

    # 眼睛
    for eye_x in (-18, 18):
        draw_snowball(pen, eye_x, 110, 5, "#1c2833")

    # 胡萝卜鼻子（橙色三角形）
    pen.penup()
    pen.goto(0, 95)
    pen.pendown()
    pen.pencolor("#e67e22")
    pen.fillcolor("#e67e22")
    pen.begin_fill()
    pen.goto(38, 88)
    pen.goto(0, 88)
    pen.goto(0, 95)
    pen.end_fill()

    # 嘴巴（微笑弧线）
    pen.penup()
    for mx, my in [(-12, 70), (0, 66), (12, 70)]:
        pen.goto(mx, my)
        pen.dot(3, "#1c2833")

    # 帽子（黑色帽身 + 帽檐）
    pen.penup()
    pen.goto(-40, 128)
    pen.pendown()
    pen.pencolor("#1a1a2e")
    pen.fillcolor("#1a1a2e")
    pen.begin_fill()
    pen.setheading(90)
    pen.forward(42)
    pen.left(90)
    pen.forward(80)
    pen.left(90)
    pen.forward(42)
    pen.left(90)
    pen.forward(80)
    pen.end_fill()
    # 帽檐
    pen.penup()
    pen.goto(-52, 128)
    pen.pendown()
    pen.begin_fill()
    pen.forward(104)
    pen.left(90)
    pen.forward(10)
    pen.left(90)
    pen.forward(104)
    pen.left(90)
    pen.forward(10)
    pen.end_fill()

    # 红围巾（脖子一圈 + 垂下的两条）
    pen.penup()
    pen.goto(-50, 35)
    pen.pendown()
    pen.pencolor("#c0392b")
    pen.fillcolor("#c0392b")
    pen.begin_fill()
    pen.setheading(0)
    pen.forward(100)
    pen.right(90)
    pen.forward(14)
    pen.right(90)
    pen.forward(100)
    pen.right(90)
    pen.forward(14)
    pen.end_fill()
    # 垂下的围巾
    pen.penup()
    pen.goto(28, 35)
    pen.pendown()
    pen.begin_fill()
    pen.setheading(-90)
    pen.forward(46)
    pen.right(90)
    pen.forward(18)
    pen.right(90)
    pen.forward(46)
    pen.end_fill()

    # 纽扣（三个黑点）
    for by in (5, -20, -45):
        pen.penup()
        pen.goto(0, by)
        pen.dot(7, "#1c2833")

    # 树枝手臂（棕色）
    pen.penup()
    pen.pencolor("#8d6e63")
    pen.pensize(6)
    pen.goto(-60, -10)
    pen.pendown()
    pen.goto(-120, -40)
    pen.goto(-135, -20)
    pen.goto(-125, -30)
    pen.penup()
    pen.goto(60, -10)
    pen.pendown()
    pen.goto(120, -40)
    pen.goto(135, -20)
    pen.goto(125, -30)
    pen.pensize(1)


def draw_titles(pen):
    """在屏幕上方绘制标题文字。"""
    pen.speed(0)
    pen.hideturtle()
    pen.penup()

    pen.goto(0, 285)
    pen.color("#ffffff")
    pen.write("初雪 · The First Snow", align="center", font=TITLE_FONT)

    pen.goto(0, 250)
    pen.color("#cfe3f7")
    pen.write("电子雪人", align="center", font=SUB_FONT)


class Snowflake:
    """一片会飘落的雪花。"""

    def __init__(self, screen):
        self.t = turtle.Turtle()
        self.t.speed(0)
        self.t.hideturtle()
        self.t.penup()

        self.size = random.choice([2, 2, 3, 3, 4])
        self.speed = random.uniform(0.6, 2.0)      # 下落速度
        self.drift = random.uniform(-0.5, 0.5)     # 水平漂移（模拟风）
        self.max_x = screen.window_width() / 2
        self.top_y = screen.window_height() / 2
        self.reset_to_top()

    def reset_to_top(self):
        """把雪花重置到屏幕顶部，随机水平位置。"""
        self.x = random.uniform(-self.max_x + 10, self.max_x - 10)
        self.y = random.uniform(0, self.top_y)

    def fall(self):
        """更新雪花位置并绘制。"""
        self.y -= self.speed
        self.x += self.drift

        # 偶尔改变漂移方向，让雪花更自然
        if random.random() < 0.02:
            self.drift = random.uniform(-0.5, 0.5)

        # 落到地面后重新从顶部开始
        if self.y < SNOW_GROUND_Y:
            self.reset_to_top()

        # 水平越界时从另一侧回来
        if self.x > self.max_x:
            self.x = -self.max_x
        elif self.x < -self.max_x:
            self.x = self.max_x

        self.t.clear()
        self.t.goto(self.x, self.y)
        self.t.dot(self.size, FLAKE_COLOR)


def main():
    frames = parse_frames_arg()

    screen = turtle.Screen()
    screen.setup(SCREEN_WIDTH, SCREEN_HEIGHT)
    screen.bgcolor(BG_COLOR)
    screen.title("电子雪人 · 初雪 The First Snow")
    screen.tracer(0, 0)  # 关闭自动刷新，手动控制动画

    pen = turtle.Turtle()
    draw_sky(pen)
    draw_ground(pen)
    draw_snowman(pen)
    draw_titles(pen)

    flakes = [Snowflake(screen) for _ in range(FLAKE_COUNT)]

    frame_count = 0
    try:
        while True:
            for flake in flakes:
                flake.fall()
            screen.update()

            if frames is not None:
                frame_count += 1
                if frame_count >= frames:
                    break
    except turtle.Terminator:
        pass  # 用户关闭了窗口
    finally:
        try:
            screen.bye()
        except Exception:
            pass


if __name__ == "__main__":
    main()


