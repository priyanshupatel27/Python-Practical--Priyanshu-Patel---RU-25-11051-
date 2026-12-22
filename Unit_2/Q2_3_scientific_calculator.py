# Name: Priyanshu Patel
# Roll No: RU-25-11051
# Unit: 2
# Question No: 2.3
# Program: Fault-Tolerant Scientific Calculator & Logger

import math

history = []  # in-memory log of valid calculations

OPERATION_NAMES = {
    "1": "Add", "2": "Subtract", "3": "Multiply", "4": "Divide",
    "5": "Power", "6": "Square root", "7": "Natural log",
    "8": "Log base 10", "9": "Sine (degrees)", "10": "Cosine (degrees)",
    "11": "Tangent (degrees)",
}
TWO_OPERAND = {"1", "2", "3", "4", "5"}


class NegativeSqrtError(Exception):
    """Custom exception for square root of a negative number."""


def compute(choice, a, b=None):
    if choice == "1":
        return a + b
    if choice == "2":
        return a - b
    if choice == "3":
        return a * b
    if choice == "4":
        if b == 0:
            raise ZeroDivisionError("cannot divide by zero")
        return a / b
    if choice == "5":
        return math.pow(a, b)  # raises OverflowError / ValueError when needed
    if choice == "6":
        if a < 0:
            raise NegativeSqrtError(f"square root of negative number {a} is not real")
        return math.sqrt(a)
    if choice == "7":
        return math.log(a)  # ValueError for a <= 0
    if choice == "8":
        return math.log10(a)
    if choice == "9":
        return math.sin(math.radians(a))
    if choice == "10":
        return math.cos(math.radians(a))
    if choice == "11":
        return math.tan(math.radians(a))
    raise ValueError("unknown operation")


def perform_operation(choice):
    status = "FAILED"
    a = b = result = None
    try:
        a = float(input("Enter first number: "))
        if choice in TWO_OPERAND:
            b = float(input("Enter second number: "))
        result = compute(choice, a, b)
    except ValueError as error:
        print(f"Error [ValueError]: {error}")
    except ZeroDivisionError as error:
        print(f"Error [ZeroDivisionError]: {error}")
    except OverflowError as error:
        print(f"Error [OverflowError]: {error}")
    except NegativeSqrtError as error:
        print(f"Error [NegativeSqrtError]: {error}")
    else:
        print(f"Result: {result}")
        history.append({"operation": OPERATION_NAMES[choice], "a": a, "b": b, "result": result})
        status = "SUCCESS"
    finally:
        print(f"[Audit] operation={OPERATION_NAMES[choice]} status={status} "
              f"valid_calculations_stored={len(history)}")


def show_history():
    if not history:
        print("No valid calculations yet.")
        return
    for index, entry in enumerate(history, start=1):
        operands = entry["a"] if entry["b"] is None else f"{entry['a']}, {entry['b']}"
        print(f"{index}. {entry['operation']}({operands}) = {entry['result']}")


def main():
    while True:
        print("\n========== Scientific Calculator ==========")
        for key, name in OPERATION_NAMES.items():
            print(f"{key}. {name}")
        print("h. Show history")
        print("0. Exit")
        choice = input("Enter choice: ").strip().lower()

        if choice == "0":
            print("Calculator closed. Final history:")
            show_history()
            break
        elif choice == "h":
            show_history()
        elif choice in OPERATION_NAMES:
            perform_operation(choice)
        else:
            print("Invalid choice.")


if __name__ == "__main__":
    main()
