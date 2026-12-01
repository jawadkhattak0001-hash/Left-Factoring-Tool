# ⚙️ Left Factoring Automation Tool

### A Python-Based Compiler Construction Project

A lightweight desktop application developed using **Python and Tkinter** to automate the process of left factoring in Context-Free Grammar (CFG). The tool identifies the longest common prefix among grammar productions and transforms them into a simplified form.

## 📌 Project Overview

Left factoring is a grammar transformation technique used in compiler construction to eliminate common prefixes from production rules. It helps prepare grammars for predictive parsing techniques such as LL(1) parsing.

This project provides a simple graphical interface where users can enter grammar productions and automatically obtain their left-factored form.

## ✨ Key Features

- **Automatic Left Factoring:** Identifies common prefixes in grammar productions.
- **Longest Common Prefix Detection:** Uses a dedicated algorithm to find the longest shared prefix.
- **New Non-Terminal Generation:** Automatically generates a new non-terminal symbol.
- **Epsilon Handling:** Uses ε when a production has no remaining symbols after factoring.
- **Graphical User Interface:** Interactive desktop interface developed with Tkinter.
- **Instant Output:** Displays the transformed grammar directly in the application.
- **Lightweight Application:** Uses Python's standard libraries without requiring external packages.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Tkinter | Graphical User Interface |
| Compiler Construction | Core subject and concept |
| String Processing | Common prefix detection |

## 📂 Project Structure

```text
Left-Factoring-Tool/
│
├── main.py       # Main application source code
├── README.md     # Project documentation
│
```

## 🚀 Getting Started

### Prerequisites

- Python 3.x
- Tkinter (usually included with standard Python installations)
- Git (optional, for cloning the repository)

### Installation

**1. Clone the repository**

```bash
git clone https://github.com/jawadkhattak0001-hash/Left-Factoring-Tool.git
```

**2. Navigate to the project directory**

```bash
cd Left-Factoring-Tool
```

**3. Run the application**

```bash
python main.py
```

## 💻 How to Use

1. Launch the application.
2. Enter a grammar production in the input field.
3. Use the required format: `A->abX|abY`
4. Click the **Perform Left Factoring** button.
5. View the transformed grammar in the output section.

## 📝 Example

**Input Grammar:**

```text
A -> abX | abY
```

**Output Grammar:**

```text
A -> abA'
A' -> X | Y
```

**Explanation:**

- The common prefix `ab` is identified.
- A new non-terminal `A'` is generated.
- The remaining productions `X` and `Y` are transferred to the new non-terminal.

## 🧠 Core Algorithm

The application uses a Longest Common Prefix algorithm.

1. Read the grammar entered by the user.
2. Separate the left-hand side and right-hand side of the production.
3. Split alternative productions using the `|` symbol.
4. Identify the longest common prefix.
5. Generate a new non-terminal.
6. Extract the remaining symbols from each production.
7. Replace an empty remainder with epsilon (ε).
8. Display the transformed grammar.

**Note:** The current implementation factors the common prefix shared by all alternatives in a single production rule. It is not a complete general-purpose CFG simplification system.

## 🎯 Learning Objectives

This project demonstrates practical understanding of:

- Compiler Construction fundamentals
- Context-Free Grammars (CFG)
- Left Factoring techniques
- String manipulation in Python
- Algorithm implementation
- GUI development using Tkinter

## 👨‍💻 Author

**Muhammad Jawad**

BS Computer Science Graduate

Pakistan

- GitHub: https://github.com/jawadkhattak0001-hash
  ⭐ If you find this project useful for learning Compiler Construction, consider giving this repository a star!

Developed as an academic project for the Compiler Construction course.

---

⭐ If you find this project useful for learning Compiler Construction, consider giving this repository a star!

**Developed as an academic project for the Compiler Construction course.**
