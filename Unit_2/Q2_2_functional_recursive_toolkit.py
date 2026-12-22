# Name: Priyanshu Patel
# Roll No: RU-25-11051
# Unit: 2
# Question No: 2.2
# Program: Functional Data Pipeline & Recursive Toolkit

OPERATIONS = 0  # global counter of operations executed


def count_operation():
    """Increment the global operation counter."""
    global OPERATIONS
    OPERATIONS += 1


# ---------- (a) Recursive functions ----------
def fibonacci(n):
    count_operation()
    if n <= 1:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)


def factorial(n):
    count_operation()
    if n <= 1:
        return 1
    return n * factorial(n - 1)


def recursive_sum(items):
    count_operation()
    if not items:
        return 0
    return items[0] + recursive_sum(items[1:])


def binary_search(items, target, low=0, high=None):
    """Recursive binary search on a sorted list. Returns index or -1."""
    count_operation()
    if high is None:
        high = len(items) - 1
    if low > high:
        return -1
    mid = (low + high) // 2
    if items[mid] == target:
        return mid
    if items[mid] < target:
        return binary_search(items, target, mid + 1, high)
    return binary_search(items, target, low, mid - 1)


# ---------- (b) Default / keyword arguments and scope ----------
def greet(name, greeting="Hello", punctuation="!"):
    count_operation()
    message = f"{greeting}, {name}{punctuation}"  # local variable
    return message


def scope_demo():
    count_operation()
    local_note = "I exist only inside scope_demo()"  # local scope
    print(f"Inside function  -> OPERATIONS = {OPERATIONS}, local_note = '{local_note}'")
    print("Positional call  :", greet("Asha"))
    print("Keyword call     :", greet(name="Ravi", punctuation="?"))
    print("Mixed call       :", greet("Meera", greeting="Hi"))
    try:
        print(local_note)  # not accessible outside the function
    except NameError:
        pass
    print("Outside function -> local_note is not visible here.")


# ---------- (c) Data pipeline with lambda, filter, map ----------
def read_numbers():
    while True:
        raw = input("Enter numbers separated by spaces (negatives allowed): ")
        try:
            return [int(token) for token in raw.split()]
        except ValueError:
            print("Invalid input: use whole numbers only.")


def run_pipeline(values):
    count_operation()
    discount = 10  # percent discount for demonstration
    cleaned = list(filter(lambda x: x >= 0, values))              # remove negatives
    evens = list(filter(lambda x: x % 2 == 0, cleaned))           # extract evens
    discounted = list(map(lambda x: round(x * (1 - discount / 100), 2), cleaned))
    squared = list(map(lambda x: x ** 2, cleaned))
    return cleaned, evens, discounted, squared


def recursive_menu():
    print("\n-- Recursive toolkit --")
    print("1. Fibonacci   2. Factorial   3. Recursive sum   4. Binary search")
    option = input("Choose option: ").strip()
    if option == "1":
        n = int(input("Enter n (0-30): "))
        if 0 <= n <= 30:
            print(f"Fibonacci({n}) = {fibonacci(n)}")
        else:
            print("Keep n between 0 and 30 (recursion grows quickly).")
    elif option == "2":
        n = int(input("Enter n (0-20): "))
        if 0 <= n <= 20:
            print(f"{n}! = {factorial(n)}")
        else:
            print("Keep n between 0 and 20.")
    elif option == "3":
        print(f"Sum = {recursive_sum(read_numbers())}")
    elif option == "4":
        items = sorted(read_numbers())
        target = int(input("Enter target value: "))
        index = binary_search(items, target)
        print(f"Sorted list: {items}")
        print(f"Found at index {index}" if index != -1 else "Target not found.")
    else:
        print("Invalid option.")


def main():
    while True:
        print("\n========== Functional Data Pipeline & Recursive Toolkit ==========")
        print("1. Recursive toolkit")
        print("2. Scope, default & keyword arguments demo")
        print("3. Data pipeline (filter / map / lambda)")
        print("4. Show total operations executed")
        print("0. Exit")
        choice = input("Enter choice: ").strip()

        if choice == "1":
            recursive_menu()
        elif choice == "2":
            scope_demo()
        elif choice == "3":
            cleaned, evens, discounted, squared = run_pipeline(read_numbers())
            print(f"Non-negative values : {cleaned}")
            print(f"Even values         : {evens}")
            print(f"Discounted (10% off): {discounted}")
            print(f"Squared values      : {squared}")
        elif choice == "4":
            print(f"Total operations executed so far: {OPERATIONS}")
        elif choice == "0":
            print("Goodbye!")
            break
        else:
            print("Invalid choice.")


if __name__ == "__main__":
    main()
