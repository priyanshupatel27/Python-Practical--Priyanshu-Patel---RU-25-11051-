# Name: Priyanshu Patel
# Roll No: RU-25-11051
# Unit: 1
# Question No: 1.1
# Program: Menu-Driven Number Theory & Pattern Suite


def read_int(prompt, minimum=None):
    """Read an integer with explicit type casting and validation."""
    while True:
        try:
            value = int(input(prompt))  # explicit type casting: str -> int
        except ValueError:
            print("Invalid input: please enter a whole number.")
            continue
        if minimum is not None and value < minimum:
            print(f"Invalid input: value must be at least {minimum}.")
            continue
        return value


def prime_factors(n):
    """Return the prime factors of n, with repetition."""
    factors = []
    divisor = 2
    while divisor * divisor <= n:
        while n % divisor == 0:
            factors.append(divisor)
            n //= divisor
        divisor += 1
    if n > 1:
        factors.append(n)
    return factors


def is_prime(n):
    if n < 2:
        return False
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            return False
    return True


def is_armstrong(n):
    digits = str(n)
    power = len(digits)
    total = 0
    for digit in digits:
        total += int(digit) ** power
    return total == n


def is_palindrome(n):
    text = str(n)
    return text == text[::-1]


def gcd(a, b):
    while b:
        a, b = b, a % b
    return a


def main():
    while True:
        print("\n========== Number Theory & Pattern Suite ==========")
        print("1. Prime factors & prime check")
        print("2. Armstrong & palindrome verification")
        print("3. GCD & LCM")
        print("4. Numeric pyramid pattern")
        print("5. (Reserved for a future option)")
        print("0. Exit")
        choice = read_int("Enter your choice: ")

        if choice == 0:
            print("Exiting program. Goodbye!")
            break
        elif choice == 1:
            n = read_int("Enter a positive integer: ", minimum=1)
            print(f"{n} is {'prime' if is_prime(n) else 'not prime'}.")
            if n > 1:
                print(f"Prime factors: {prime_factors(n)}")
            else:
                print("1 has no prime factors.")
        elif choice == 2:
            n = read_int("Enter a non-negative integer: ", minimum=0)
            print(f"Armstrong number: {'Yes' if is_armstrong(n) else 'No'}")
            print(f"Palindrome: {'Yes' if is_palindrome(n) else 'No'}")
        elif choice == 3:
            a = read_int("Enter the first positive number: ", minimum=1)
            b = read_int("Enter the second positive number: ", minimum=1)
            g = gcd(a, b)
            print(f"GCD = {g}, LCM = {a * b // g}")
        elif choice == 4:
            rows = read_int("Enter the number of rows: ", minimum=1)
            for i in range(1, rows + 1):
                for j in range(1, i + 1):
                    print(j, end=" ")
                print()
        elif choice == 5:
            pass  # placeholder for a future option
        else:
            print("Invalid choice. Please try again.")
            continue


if __name__ == "__main__":
    main()
