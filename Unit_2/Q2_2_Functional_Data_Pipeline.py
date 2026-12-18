# Name: Sourav Kumar | Roll No: RU-25-11453 | Unit: 2 | Question: 2.2
# Functional Data Pipeline & Recursive Toolkit

operations = 0

def fibonacci(n):
    if n <= 1:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)

def factorial(n):
    if n <= 1:
        return 1
    return n * factorial(n - 1)

def recursive_sum(values):
    if not values:
        return 0
    return values[0] + recursive_sum(values[1:])

def binary_search(values, target, low=0, high=None):
    if high is None:
        high = len(values) - 1
    if low > high:
        return -1
    mid = (low + high) // 2
    if values[mid] == target:
        return mid
    if target < values[mid]:
        return binary_search(values, target, low, mid - 1)
    return binary_search(values, target, mid + 1, high)

def tracked_operation(value, multiplier=1):
    global operations
    operations += 1
    return value * multiplier

def describe(name="Student", *, course="Python"):
    return f"{name} is learning {course}."

def main():
    while True:
        print("\\n1.Fibonacci 2.Factorial 3.Recursive sum 4.Binary search")
        print("5.Function arguments/scope 6.Data pipeline 0.Exit")
        choice = input("Choice: ").strip()
        if choice == "0":
            break
        try:
            if choice == "1":
                n = int(input("Number of terms: "))
                if not 0 <= n <= 20: raise ValueError
                print([fibonacci(i) for i in range(n)])
            elif choice == "2":
                n = int(input("Non-negative integer: "))
                if not 0 <= n <= 900: raise ValueError
                print("Factorial:", factorial(n))
            elif choice == "3":
                nums = list(map(int, input("Enter integers separated by spaces: ").split()))
                print("Recursive sum:", recursive_sum(nums))
            elif choice == "4":
                nums = sorted(map(int, input("Enter integers separated by spaces: ").split()))
                target = int(input("Target: "))
                print("Sorted list:", nums, "| Index:", binary_search(nums, target))
            elif choice == "5":
                name = input("Name (blank for Student): ").strip()
                course = input("Course (blank for Python): ").strip()
                print(describe(name or "Student", course=course or "Python"))
                print("Tracked result:", tracked_operation(10, multiplier=2))
                print("Global operation count:", operations)
            elif choice == "6":
                nums = list(map(float, input("Enter numbers separated by spaces: ").split()))
                clean = list(filter(lambda x: x >= 0, nums))
                evens = list(filter(lambda x: x % 2 == 0, clean))
                transformed = list(map(lambda x: round(x ** 2 * 0.9, 2), evens))
                print("Non-negative values:", clean)
                print("Even values:", evens)
                print("Squared values after 10% discount:", transformed)
            else:
                print("Invalid choice.")
        except (ValueError, RecursionError):
            print("Invalid input or value outside the supported range.")

if __name__ == "__main__":
    main()
