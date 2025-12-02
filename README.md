# Number Guessing Game 🎯

A simple **console-based number guessing game** written in Python.

The computer randomly picks a number between **1 and 100** and the player has a limited
number of attempts to guess it. After each guess, the game tells the player whether
the guess is **too high**, **too low**, or **correct**.

---

## 🔧 Tech Stack

- Language: **Python 3**
- IDE / Editor: **Visual Studio Code**
- Version Control: **Git & GitHub**

---

## 🚀 How to Run

1. Clone the repository:
   ```bash
   git clone https://github.com/your-username/number-guessing-game.git
   cd number-guessing-game
   ```

2. (Optional) Create a virtual environment.

3. Run the game:
   ```bash
   python src/main.py
   ```

---

## 🎮 Game Rules & Features

- Computer selects a random number between **1 and 100**.
- Player gets **7 attempts** to guess the correct number.
- Input validation for non-numeric values and out-of-range numbers.
- Clear feedback after each guess: *too high*, *too low*, or *correct*.
- Beginner-friendly, fully commented code.

---

## 📸 Screenshots

| Game Start | Correct Guess | Game Over |
|-----------|---------------|-----------|
| ![Start](screenshots/game_start.png) | ![Win](screenshots/game_win.png) | ![Lose](screenshots/game_lose.png) |

---

## 📁 Repository Structure

```text
number-guessing-game/
├── src/
│   └── main.py
├── docs/
│   ├── overview.md
│   └── development_process.md
├── screenshots/
│   ├── game_start.png
│   ├── game_win.png
│   └── game_lose.png
├── .gitignore
└── README.md
```

---

## 🧠 Git Commands Used (Example Workflow)

```bash
git init
git add .
git commit -m "Initial commit: add number guessing game"
git branch feature-validation
git checkout feature-validation
git commit -am "Add input validation and attempts limit"
git checkout main
git merge feature-validation
git remote add origin https://github.com/your-username/number-guessing-game.git
git push -u origin main
```

---

## 🔮 Future Improvements

- Add difficulty levels (easy, medium, hard).
- Store high scores in a file.
- Add option to replay without restarting the program.
- Turn it into a small GUI game using Tkinter or a web version using Flask.

