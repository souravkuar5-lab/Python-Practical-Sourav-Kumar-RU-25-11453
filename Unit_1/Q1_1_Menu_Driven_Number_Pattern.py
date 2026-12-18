# Name: Sourav Kumar | Roll No: RU-25-11453 | Unit: 1 | Question: 1.1
# Menu-Driven Number Theory & Pattern Suite

import math

def prime_check(n):
    if n < 2:
        return False
    for i in range(2, math.isqrt(n) + 1):
        if n % i == 0:
            return False
    return True

def prime_factors(n):
    factors, d = [], 2
    while d * d <= n:
        while n % d == 0:
            factors.append(d)
            n //= d
        d += 1
    if n > 1:
        factors.append(n)
    return factors

def is_armstrong(n):
    digits = str(abs(n))
    return sum(int(d) ** len(digits) for d in digits) == n

def is_palindrome(n):
    return str(n) == str(n)[::-1]

def main():
    while True:
        print("\\n1.Prime factors/check  2.Armstrong/Palindrome")
        print("3.GCD/LCM  4.Numeric pyramid  5.Future option  0.Exit")
        try:
            choice = int(input("Enter choice: "))
        except ValueError:
            print("Enter a valid integer.")
            continue

        if choice == 0:
            print("Program ended.")
            break
        elif choice == 1:
            try:
                n = int(input("Enter a positive integer: "))
                if n <= 0:
                    raise ValueError
                print("Prime:", prime_check(n))
                print("Prime factors:", prime_factors(n))
            except ValueError:
                print("Please enter a positive integer.")
                continue
        elif choice == 2:
            try:
                n = int(input("Enter an integer: "))
                print("Armstrong:", is_armstrong(n))
                print("Palindrome:", is_palindrome(n))
            except ValueError:
                print("Invalid integer.")
                continue
        elif choice == 3:
            try:
                a = int(input("Enter first integer: "))
                b = int(input("Enter second integer: "))
                g = math.gcd(a, b)
                l = 0 if g == 0 else abs(a * b) // g
                print("GCD:", g, "LCM:", l)
            except ValueError:
                print("Invalid integer.")
                continue
        elif choice == 4:
            try:
                rows = int(input("Number of rows (1-9): "))
                if not 1 <= rows <= 9:
                    raise ValueError
                for i in range(1, rows + 1):
                    for j in range(1, i + 1):
                        print(j, end=" ")
                    print()
            except ValueError:
                print("Enter rows from 1 to 9.")
                continue
        elif choice == 5:
            pass  # Placeholder for a future option.
            print("This option is under development.")
        else:
            print("Invalid choice.")
            continue

if __name__ == "__main__":
    main()
