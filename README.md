# 🎲 Dice Rolling Simulator - Python Console Tool

A simple console application that simulates the rolling of two six-sided dice. This project is ideal for beginners to practice:

* Using the core **`random` module** for simulation.
* Implementing **`while True` loops** for continuous operation.
* Handling simple user input and conditional game feedback.

---

## ✨ Features

* **Continuous Rolling:** Players can roll the dice repeatedly without restarting the program.
* **Dual Dice:** Simulates two standard six-sided dice (D6).
* **Special Outcomes:** Provides fun, conditional messages for specific totals (e.g., "Snake Eyes," "Lucky Seven").
* **Clean Exit:** Allows the user to quit the simulator gracefully.

---

## 🚀 How to Run the Simulator

### 1. Prerequisites

You only need **Python 3** installed on your machine.

### 2. Setup and Execution

1.  **Save the Code:** Save the Python code into a file named `dice.py`.
2.  **Open Terminal:** Open your command prompt or terminal application.
3.  **Run the Script:** Execute the file using the Python interpreter:

    ```bash
    python dice.py
    ```

### 3. Usage Instructions

The simulator will prompt you to enter a command:

| Command | Action |
| :--- | :--- |
| `R` or `r` | Rolls both dice and displays the result and total. |
| `Q` or `q` | Quits the program and returns to the terminal. |

---

## 🧠 Code Breakdown Highlights

| Code Snippet | Concept | Purpose in Game |
| :--- | :--- | :--- |
| `import random` | **Module Import** | Brings in the necessary library to generate random numbers. |
| `random.randint(1, 6)` | **Random Numbers** | Generates a random whole number between 1 and 6 (inclusive) to simulate a single die roll. |
| `while True:` | **Infinite Loop** | Keeps the program running continuously until a `break` command is executed. |
| `if command == 'q': break` | **Graceful Exit** | This is the specific conditional check that terminates the `while True` loop and ends the program. |
| `if total == 7:` | **Conditional Logic** | Used to check the sum of the dice rolls and provide unique feedback to the player. |

---

## 🔧 Challenges for Practice

Want to expand this simulator? Try these challenges:

1.  **Selectable Dice:** Ask the user at the start how many dice they want to roll (e.g., 1, 2, or 3) and use a loop to roll that number of dice.
2.  **Custom Dice Sizes:** Allow the user to specify the size of the dice (e.g., a four-sided die: `random.randint(1, 4)`).
3.  **Roll History:** Create a list to store the results of the last five rolls, and display this history to the user upon request.
