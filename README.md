# 🛒 Catch the Fruit

[![Python](https://img.shields.io/badge/Python-3.8%2B-blue?logo=python&logoColor=white)](https://www.python.org/downloads/)
[![Pygame](https://img.shields.io/badge/Pygame-2.x-green)](https://www.pygame.org/news)
[![Status](https://img.shields.io/badge/status-playable-brightgreen)](#-how-to-play)

A fast-paced arcade game built with **Python** and **Pygame**. Move the cart, catch the falling fruit, dodge the bombs, and grab golden bonus items to climb the levels!

---

## 📸 Screenshots

> Click any screenshot to open it in full size.

| Gameplay | Bombs & Bonus | Game Over |
|:---:|:---:|:---:|
| [![Bombs and gold](screenshots/bombs-and-apple.png)](screenshots/bombs-and-apple.png) | [![Game over](screenshots/game-over.png)](screenshots/game-over.png) |
| [Open full size](screenshots/bombs-and-apple.png) | [Open full size](screenshots/game-over.png) |

---

## 📑 Table of Contents

- [Features](#-features)
- [How to Play](#-how-to-play)
- [Installation](#-installation)
- [Project Structure](#-project-structure)
- [Customization](#-customization)
- [Troubleshooting](#-troubleshooting)
- [Roadmap](#-roadmap)

---

## ✨ Features

- 🛒 Custom cart image (`carts.png`)
- 🍎 Multiple objects falling at the same time
- 💣 Bombs that cost you a life if you catch them
- 🌟 Golden bonus items worth 5 points
- 📈 Difficulty that rises with every level (faster items, faster spawns, more on screen)
- 🔊 Sound effects and looping background music
- 🛟 Safe fallbacks: missing images or sounds will not crash the game

---

## 🎮 How to Play

### Controls

| Key | Action |
|---|---|
| ← / A | Move cart left |
| → / D | Move cart right |
| R | Restart after Game Over |

### Scoring and Rules

| Item | If you catch it | If you miss it |
|---|---|---|
| 🍎 Apple | +1 point | Lose 1 life |
| 🌟 Gold | +5 points | Nothing |
| 💣 Bomb | Lose 1 life | Nothing (dodge it!) |

- You start with **3 lives**.
- Every **10 points** you move up a level.
- Higher levels mean faster items, quicker spawns, and a higher bomb chance.

---

## 🚀 Installation

**1. Make sure Python is installed** — [download Python](https://www.python.org/downloads/) (3.8 or newer).

**2. Install Pygame**

```bash
pip install pygame
```

**3. Run the game**

```bash
python main.py
```

Need help with Pygame? See the [official Pygame documentation](https://www.pygame.org/docs/).

---

## 📁 Project Structure

```
catch-the-fruit/
├── main.py 
├── Images/
│   ├── carts.png
│   ├── apple.png
│   ├── gold.png
│   └── bomb.png     
├── Sounds/
│   ├── catch.mp3
│   ├── miss.mp3
│   └── music.mp3
├── screenshots/
│   ├── bombs-and-apple.png
│   └── game-over.png
└── README.md
```

---

## 🛠 Customization

Open [`main.py`](main.py) and tweak these values near the top:

| Setting | Default | What it does |
|---|---|---|
| `CART_WIDTH` | `120` | Cart image width (height scales automatically) |
| `ITEM_SIZE` | `40` | Size of falling items |
| `START_LIVES` | `3` | Lives at the start |
| `POINTS_PER_LEVEL` | `10` | Points needed per level |

For difficulty, edit these functions:

- `spawn_interval()` – time between spawns
- `max_items()` – how many items can be on screen
- `pick_kind()` – chances of bombs and gold items

---

## 🧰 Troubleshooting

| Problem | Fix |
|---|---|
| `ModuleNotFoundError: No module named 'pygame'` | Run `pip install pygame` |
| Cart or items look like plain shapes | Check that the PNG files are in the same folder as `main.py` and named exactly as above |
| No sound | Check the `Sounds/` folder and file names (`catch.mp3`, `miss.mp3`, `music.mp3`) |
| Screenshots not showing in this README | Create a `screenshots/` folder and add the two images with the exact names shown above |

---

## 🗺 Roadmap

- [ ] High score saving
- [ ] Start menu and pause (P)
- [ ] Power-ups (slow motion, wider cart, shield)
- [ ] Background image and particle effects

---

Made with ❤️ using [Python](https://www.python.org/) and [Pygame](https://www.pygame.org/).
