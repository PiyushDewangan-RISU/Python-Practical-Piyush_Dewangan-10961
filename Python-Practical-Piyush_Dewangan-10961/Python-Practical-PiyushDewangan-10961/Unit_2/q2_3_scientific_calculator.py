# Name     : Piyush Dewangan
# Roll No  : 10961
# Unit     : 2
# Question : 2.3 - Fault-Tolerant Scientific Calculator & Logger
import math


class NegativeRootError(Exception):
    """Custom exception raised for square root of a negative number."""


history = []        # in-memory list of valid calculations


def add(a, b): return a + b
def sub(a, b): return a - b
def mul(a, b): return a * b
def div(a, b): return a / b          # may raise ZeroDivisionError
def power(a, b): return math.pow(a, b)   # may raise OverflowError/ValueError


def sqrt(a):
    if a < 0:
        raise NegativeRootError("Cannot take square root of a negative number.")
    return math.sqrt(a)


def log(a, base=10):
    return math.log(a, base)         # ValueError for a <= 0


def trig(func, deg):
    return func(math.radians(deg))


BINARY = {"1": ("Add", add, "+"), "2": ("Subtract", sub, "-"),
          "3": ("Multiply", mul, "*"), "4": ("Divide", div, "/"),
          "5": ("Power", power, "^")}


def calculate(choice):
    """Return (expression, result) for the chosen operation."""
    if choice in BINARY:
        name, fn, sym = BINARY[choice]
        a = float(input("Enter first number : "))
        b = float(input("Enter second number: "))
        return f"{a} {sym} {b}", fn(a, b)
    a = float(input("Enter number (angle in degrees for trig): "))
    if choice == "6":
        return f"sqrt({a})", sqrt(a)
    if choice == "7":
        return f"log10({a})", log(a)
    if choice == "8":
        return f"sin({a})", trig(math.sin, a)
    if choice == "9":
        return f"cos({a})", trig(math.cos, a)
    if choice == "10":
        return f"tan({a})", trig(math.tan, a)
    raise ValueError("Invalid menu choice.")


def main():
    while True:
        print("\n===== SCIENCE CALC =====")
        print("1.Add 2.Sub 3.Mul 4.Div 5.Power 6.Sqrt 7.Log10 8.Sin 9.Cos 10.Tan")
        print("11.Show history   0.Exit")
        choice = input("Choice: ").strip()
        if choice == "0":
            break
        if choice == "11":
            print("History:", *history, sep="\n  ") if history else print("  Empty")
            continue
        status = "FAILED"
        try:
            expr, result = calculate(choice)
        except ZeroDivisionError:
            print("  Error: Division by zero is not allowed.")
        except NegativeRootError as e:
            print("  Error:", e)
        except OverflowError:
            print("  Error: Result too large (overflow).")
        except ValueError as e:
            print("  Error: Invalid value ->", e)
        else:
            print(f"  Result: {expr} = {result:.6g}")
            history.append({"expression": expr, "result": result})
            status = "SUCCESS"
        finally:
            print(f"  [Audit] Operation {choice}: {status} | "
                  f"Valid calculations stored: {len(history)}")
    print("Goodbye!")


if __name__ == "__main__":
    main()
