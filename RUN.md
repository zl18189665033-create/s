# 运行说明（浏览器 / 终端）

## 0) 一键打开（推荐）

```bash
python3 launch_game.py
```

会自动：
- 启动本地服务器
- 自动打开默认浏览器到游戏页面

停止方式：在终端按 `Ctrl + C`。

## 1) 浏览器直接打开（最简单）

在项目目录中找到 `snake_like_game.html`，直接双击即可。

也可以用命令行打开：

```bash
# Linux
xdg-open snake_like_game.html

# macOS
open snake_like_game.html

# Windows (PowerShell)
start snake_like_game.html
```

## 2) 如果双击打不开：用本地静态服务器

```bash
python3 -m http.server 8000
```

然后在浏览器访问：

- http://127.0.0.1:8000/snake_like_game.html

## 3) 不用浏览器：终端版本

```bash
python3 snake_like_game.py
```

控制：方向键 / WASD，`Q` 退出，结束后按 `R` 重开。
