# Name: Sourav Kumar | Roll No: RU-25-11453 | Unit: 2 | Question: 2.3
# Fault-Tolerant Scientific Calculator & Logger

import math

class NegativeSqrtError(Exception):
    pass

def calculate(operation, a, b=None):
    if operation == "add": return a + b
    if operation == "subtract": return a - b
    if operation == "multiply": return a * b
    if operation == "divide": return a / b
    if operation == "power": return a ** b
    if operation == "sqrt":
        if a < 0: raise NegativeSqrtError("Square root of a negative number is not real.")
        return math.sqrt(a)
    if operation == "log": return math.log(a)
    if operation == "sin": return math.sin(math.radians(a))
    if operation == "cos": return math.cos(math.radians(a))
    if operation == "tan": return math.tan(math.radians(a))
    raise ValueError("Unknown operation")

def main():
    history = []
    menu = "add, subtract, multiply, divide, power, sqrt, log, sin, cos, tan"
    print("Operations:", menu)
    while True:
        op = input("\\nOperation (or exit): ").strip().lower()
        if op == "exit":
            break
        status = "FAILED"
        try:
            a = float(input("Enter first value: "))
            b = None
            if op in {"add", "subtract", "multiply", "divide", "power"}:
                b = float(input("Enter second value: "))
            result = calculate(op, a, b)
            if isinstance(result, complex) or not math.isfinite(result):
                raise OverflowError("Result is outside the supported numeric range.")
        except ZeroDivisionError:
            print("Error: division by zero.")
        except NegativeSqrtError as error:
            print("Error:", error)
        except OverflowError as error:
            print("Overflow:", error)
        except ValueError as error:
            print("Invalid input/operation:", error)
        else:
            status = "SUCCESS"
            entry = f"{op}({a}{', ' + str(b) if b is not None else ''}) = {result}"
            history.append(entry)
            print("Result:", result)
        finally:
            print("Audit status:", status)
    print("\\nValid calculation history:")
    for item in history:
        print(item)

if __name__ == "__main__":
    main()
