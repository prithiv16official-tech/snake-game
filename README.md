# 🐍 Snake Game

A basic Snake Game built using **Python** and the `curses` library. The player controls the snake using the arrow keys, eats food to increase the score and grow the snake, and must avoid colliding with the walls or itself.

## 🎮 Features

- 🐍 Snake movement using arrow keys
- 🍎 Randomly generated food
- 📈 Score tracking
- 🐍 Snake grows when it eats food
- 💥 Game ends when the snake hits a wall
- 💥 Game ends when the snake collides with itself
- ⏸️ Space Bar to pause/resume
- 🚪 Esc key to exit the game

## 🛠️ Technologies Used

- **Python**
- **curses**
- **random**

## 📋 Requirements

Python 3.x is required.

For Windows, install the `windows-curses` package:

```bash
pip install windows-curses
```

For Linux/macOS, `curses` is generally available with Python.

## ▶️ How to Run

1. Clone or download the project.

2. Open the project folder in the terminal.

3. Install the required package if you are using Windows:

```bash
pip install windows-curses
```

4. Run the game:

```bash
python main.py
```

## 🎮 Controls

| Key | Action |
|---|---|
| ⬆️ Arrow Up | Move Up |
| ⬇️ Arrow Down | Move Down |
| ⬅️ Arrow Left | Move Left |
| ➡️ Arrow Right | Move Right |
| Space | Pause / Resume |
| Esc | Exit Game |

## 🕹️ How to Play

1. Start the game.
2. Use the arrow keys to control the snake.
3. Move the snake toward the `*` food.
4. Eating the food increases your score and makes the snake longer.
5. Avoid hitting the walls.
6. Avoid hitting the snake's own body.
7. The game ends when a collision occurs.

## 📂 Project Structure

```text
Snake-Game/
│
├── main.py
└── README.md
```

## 🧠 Concepts Used

This project helps demonstrate:

- Loops
- Conditional statements
- Functions
- Lists
- Random number generation
- Keyboard input handling
- Collision detection
- Game state management
- Real-time game logic

## 📸 Game Controls

```text
        ↑
        |
    ←   🐍   →
        |
        ↓

Space → Pause / Resume
Esc   → Exit
```

## 🚀 Future Improvements

Possible improvements include:

- Add different difficulty levels
- Add a high-score system
- Add sound effects
- Add a start menu
- Add different food types
- Add increasing speed as the score increases
- Add colorful graphics

## 👨‍💻 Author

**Prithiv S**

ECE Student | Python & Embedded Systems Enthusiast

---

⭐ If you found this project useful, consider giving it a star!
