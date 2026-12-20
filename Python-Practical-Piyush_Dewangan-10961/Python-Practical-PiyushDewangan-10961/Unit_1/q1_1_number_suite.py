# Name     : Piyush Dewangan
# Roll No  : 10961
# Unit     : 1
# Question : 1.1 - Menu-Driven Number Theory & Pattern Suite


def read_positive_int(prompt):
    """Read a positive integer with explicit type casting and validation."""
    while True:
        text = input(prompt).strip()
        try:
            value = int(text)          # explicit type casting str -> int
        except ValueError:
            print("  Invalid input! Please enter a whole number.")
            continue
        if value <= 0:
            print("  Number must be greater than 0.")
            continue
        return value


def prime_factors_and_check(n):
    is_prime = n > 1
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            is_prime = False
            break
    print(f"  {n} is {'a prime' if is_prime else 'not a prime'} number.")
    factors, temp, d = [], n, 2
    while temp > 1:
        while temp % d == 0:
            factors.append(d)
            temp //= d
        d += 1
    print(f"  Prime factors of {n}: {factors if factors else 'None'}")


def armstrong_and_palindrome(n):
    digits = str(n)
    power = len(digits)
    total = sum(int(d) ** power for d in digits)
    print(f"  {n} is {'an' if total == n else 'not an'} Armstrong number.")
    print(f"  {n} is {'a' if digits == digits[::-1] else 'not a'} Palindrome.")


def gcd_lcm(a, b):
    x, y = a, b
    while y:
        x, y = y, x % y
    print(f"  GCD({a}, {b}) = {x}")
    print(f"  LCM({a}, {b}) = {a * b // x}")


def pyramid(rows):
    for i in range(1, rows + 1):
        print("  " + " " * (rows - i) + " ".join(str(i) for _ in range(i)))


def main():
    while True:
        print("\n===== NUMBER LAB =====")
        print("1. Prime factors & prime check")
        print("2. Armstrong & Palindrome check")
        print("3. GCD & LCM")
        print("4. Numeric pyramid pattern")
        print("5. (Coming soon)")
        print("0. Exit")
        choice = input("Enter your choice: ").strip()

        if choice not in ("0", "1", "2", "3", "4", "5"):
            print("  Invalid choice! Try again.")
            continue                    # re-prompt on invalid choice
        if choice == "0":
            print("Thank you! Exiting...")
            break                       # exit the loop
        elif choice == "1":
            prime_factors_and_check(read_positive_int("Enter a number: "))
        elif choice == "2":
            armstrong_and_palindrome(read_positive_int("Enter a number: "))
        elif choice == "3":
            a = read_positive_int("Enter first number: ")
            b = read_positive_int("Enter second number: ")
            gcd_lcm(a, b)
        elif choice == "4":
            pyramid(read_positive_int("Enter number of rows: "))
        elif choice == "5":
            pass                        # placeholder for a future option
            print("  This option will be added in a future version.")


if __name__ == "__main__":
    main()
