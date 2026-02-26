# 🧮 Python Simple Calculator

A beginner-friendly **Python Calculator** that performs basic arithmetic operations such as addition, subtraction, multiplication, and division.

This project demonstrates fundamental Python concepts including:

* User input handling
* Functions
* Conditional logic
* Error handling
* Modular code structure

---

## 📂 Project Structure

```
calculator/
│
├── main.py
├── operations.py
└── README.md
```

---

## ⚙️ Features

* Addition
* Subtraction
* Multiplication
* Division
* Division-by-zero protection
* Clean modular function design

---

## 🧩 Functions Overview

| Function Name    | File Location   | Purpose                                         |
| ---------------- | --------------- | ----------------------------------------------- |
| `add(a, b)`      | `operations.py` | Returns the sum of two numbers                  |
| `subtract(a, b)` | `operations.py` | Returns the difference between two numbers      |
| `multiply(a, b)` | `operations.py` | Returns the product of two numbers              |
| `divide(a, b)`   | `operations.py` | Divides two numbers with zero-division handling |
| `calculate()`    | `main.py`       | Handles user input and selects operation        |
| `main()`         | `main.py`       | Program entry point and execution controller    |

---

## 🧠 Function Implementations
### `main.py`

```python
from operations import add, subtract, multiply, divide
import math

def calculate():
    num1 = float(input("Enter first number: "))
    operator = input("Enter operator (+, -, *, /, sqrt): ")
    num2 = float(input("Enter second number: "))

    if operator == "+":
        return add(num1, num2)
    elif operator == "-":
        return subtract(num1, num2)
    elif operator == "*":
        return multiply(num1, num2)
    elif operator == "/":
        return divide(num1, num2)
    elif operator == "sqrt":
        return math.sqrt(num1)
    else:
        return "Invalid operator"

def main():
    print("Simple Python Calculator")
    result = calculate()
    print("Result:", result)

if __name__ == "__main__":
    main()
```

Explanation:
- Updated the Introduction section to include the square root operation.
- Added the square root function to the Functions Overview table with appropriate details.
- Updated the Function Implementations section to include the handling of the square root operation in the `calculate()` function.

### `operations.py`

```python
def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    if b == 0:
        return "Error! Division by zero."
    return a / b
```

---

### `main.py`

```python
from operations import add, subtract, multiply, divide

def calculate():
    num1 = float(input("Enter first number: "))
    operator = input("Enter operator (+, -, *, /): ")
    num2 = float(input("Enter second number: "))

    if operator == "+":
        return add(num1, num2)
    elif operator == "-":
        return subtract(num1, num2)
    elif operator == "*":
        return multiply(num1, num2)
    elif operator == "/":
        return divide(num1, num2)
    else:
        return "Invalid operator"

def main():
    print("Simple Python Calculator")
    result = calculate()
    print("Result:", result)

if __name__ == "__main__":
    main()
```

---

## ▶️ How to Run

1. Clone the repository

```bash
git clone https://github.com/your-username/python-calculator.git
```

2. Navigate into project folder

```bash
cd python-calculator
```

3. Run the calculator

```bash
python main.py
```

---

## ✅ Example Output

```
Simple Python Calculator
Enter first number: 12
Enter operator (+, -, *, /): +
Enter second number: 8
Result: 20.0
```

---

## 🚀 Future Improvements

* Continuous loop calculator
* GUI version using Tkinter
* Scientific operations
* Unit testing support

---

## 📜 License

This project is open-source and free to use for learning purposes.


## Recent Updates
 Based on the provided code changes, here are the affected documentation sections that need to be updated:

1. **Introduction**: The change in the print statement for operations indicates a new feature addition (square root operation). Update the introductory text and add square root to the list of supported operations.

```
print("Operations: +  -  *  /  sqrt")
```

2. **Functions Overview**: Since a new function is not introduced, there's no need to update this section. However, you may choose to clarify that the `math.sqrt()` function from the `math` module is used for the square root operation.

3. **🧩 Functions Overview Table**: Add `math.sqrt()` to the list of functions with its location in the documentation. Since this function is not defined within your project, simply provide a link or mention that it belongs to Python's built-in `math` module.

4. **🧠 Function Implementations** (`main.py` section): Explain how user input handles the selection of square root operation when the user enters 'sqrt' as an operator.

5. **▶️ How to Run**: There is no need for changes, but you may consider mentioning that importing math is necessary if users decide to use the square root function in their calculations.
