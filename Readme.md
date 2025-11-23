# 🎮 CLI Tic-Tac-Toe

A classic, lightweight implementation of Tic-Tac-Toe (Noughts and Crosses) that runs directly in your terminal. This project is written in pure Python and features two-player local gameplay.

---

## 📋 Table of Contents
* [About the Game](#about-the-game)
* [Features](#features)
* [Prerequisites](#prerequisites)
* [How to Run](#how-to-run)
* [How to Play](#how-to-play)
* [Code Structure](#code-structure)

---

## 🧐 About the Game

This is a logic-based command-line interface (CLI) game where two players take turns marking spaces in a 3×3 grid. The player who succeeds in placing three of their marks in a horizontal, vertical, or diagonal row wins the game.

---

## ✨ Features

* **Multiplayer (Hotseat):** Play against a friend on the same computer.
* **Random Start:** The game randomly selects which player (X or O) goes first.
* **Input Validation:** Prevents players from overwriting moves or entering invalid characters/numbers.
* **Win & Draw Detection:** Automatically detects all 8 winning combinations or a tied board.
* **Visual Guide:** Displays a numerical mapping (1-9) at the start to help players choose positions.

---

## ⚙️ Prerequisites

To run this game, you only need Python installed on your machine.

* **Python 3.x** (The code utilizes standard libraries only).

To check if you have Python installed, run this in your terminal:
```bash
python --version