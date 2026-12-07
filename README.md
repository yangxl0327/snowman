# 电子雪人 · 初雪 ❄️

一个用 **Python 标准库 `turtle`** 绘制的「电子雪人」动画：深蓝夜空、漫天飘雪、戴帽子围巾的可爱雪人，配乐灵感来自《初雪 The First Snow》。

## 🌐 在线预览（点开即可观看动画）

👉 **https://yangxl0327.github.io/snowman/**

> 在线版用 HTML5 Canvas 实现，浏览器打开即看下雪动画，无需安装任何东西。
> 桌面版见下方 `snowman.py`（Python turtle）。

## ✨ 功能特性

- 🌌 深蓝色夜空，点缀星星与月亮
- ⛄ 一个完整的雪人：帽子、红围巾、胡萝卜鼻子、纽扣、树枝手臂
- ❄️ 漫天飘落的雪花动画（循环播放，雪花带自然漂移）
- 🎵 主题标题「初雪 · The First Snow」

## 🚀 运行方法

```bash
python snowman.py
```

按窗口右上角 ✕ 即可退出动画。

### 可选参数

```bash
# 只运行 60 帧后自动退出（用于自动化 / 冒烟测试）
python snowman.py --frames 60
```

## 📦 依赖

**零第三方依赖**，仅使用 Python 标准库（`turtle`、`random`、`sys`）。

要求：Python 3.x（自带 `tkinter`/`turtle`）。Windows、macOS、Linux 均可运行。

> 提示：部分 Linux 发行版需要额外安装 tkinter，例如
> `sudo apt install python3-tk`。

## 📁 项目结构

```
.
├── snowman.py        # 主程序（下雪 + 雪人动画）
├── README.md
└── requirements.txt  # 无第三方依赖（占位说明）
```

## 🎨 效果预览

运行后你将看到：

- 屏幕中央是一个白色雪人，戴着黑色礼帽和红围巾
- 深蓝夜空中有月亮和星星
- 白色雪地上，数十片雪花缓缓飘落、循环不息

## 📄 许可证

MIT License
