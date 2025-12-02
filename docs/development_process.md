# Development Process & Future Improvements

## 1. Planning

- Selected the **Number Guessing Game (Python)** from the list of allowed mini projects.
- Decided to use a single `main.py` file to keep the project beginner-friendly.
- Defined the basic rules: number range (1–100) and 7 attempts.

## 2. Environment Setup

- Installed and opened **Visual Studio Code**.
- Created the project folder and `src/` directory.
- Initialised a Git repository using `git init`.
- Created `.gitignore` to exclude unnecessary files.

## 3. Implementation

- Wrote the first version of the game: generate random number, single guess.
- Added a loop to allow multiple attempts.
- Added validation for non-numeric and out-of-range inputs.
- Improved print statements for better user experience.

## 4. Git & GitHub Workflow

Example commits used during development:

1. `Initial commit: add basic game logic`
2. `Add attempts limit and validation`
3. `Refactor code and improve messages`
4. `Add README and docs folder`
5. `Add screenshots and final clean up`

After testing, the project was pushed to GitHub using:

```bash
git remote add origin https://github.com/your-username/number-guessing-game.git
git push -u origin main
```

## 5. Future Improvements

- Add colours and better formatting in the terminal output.
- Implement difficulty modes with different number ranges and attempts.
- Store statistics such as total games played and win rate in a file.
- Convert this console game into a GUI or web-based version.

## 6. Collaboration (Optional Bonus)

For collaboration, a second contributor could:

- Create a feature branch such as `feature-highscore`.
- Implement new functionality and raise a **Pull Request** on GitHub.
- Request a code review before merging into the `main` branch.
