# Name        : Aishwary Tiwari
# Roll Number : Your Roll No
# Unit        : 1 - Python Fundamentals, Strings & Tuples
# Question No : 1.1 - Menu-Driven Number Theory & Pattern Suite
#
# Concepts    : data types, type casting, operators, while / for loops,
#               if-elif-else, continue, pass, break
"""Menu-driven console program:
   (a) Prime check & prime factors     (b) Armstrong & Palindrome check
   (c) GCD / LCM using operators       (d) Nested-loop numeric pyramid
"""


# --------------------------------------------------------------------------
# Input helper: explicit type casting (str -> int) + validation
# --------------------------------------------------------------------------
def read_int(prompt, minimum=None, maximum=None):
    """Keep asking until the user enters a valid whole number in range."""
    while True:
        raw = input(prompt).strip()          # input() always returns a str
        try:
            value = int(raw)                 # explicit type casting: str -> int
        except ValueError:
            print("  [!] Invalid input. Please enter a whole number (e.g. 25).")
            continue                         # re-prompt
        if minimum is not None and value < minimum:
            print(f"  [!] Number must be >= {minimum}.")
            continue
        if maximum is not None and value > maximum:
            print(f"  [!] Number must be <= {maximum}.")
            continue
        return value


# --------------------------------------------------------------------------
# (a) Prime check & prime factors
# --------------------------------------------------------------------------
def is_prime(n):
    if n < 2:
        return False
    i = 2
    while i * i <= n:                        # only test divisors up to sqrt(n)
        if n % i == 0:
            return False
        i += 1
    return True


def prime_factors(n):
    """Return the list of prime factors of n (with repetition)."""
    factors = []
    divisor = 2
    while n > 1:
        while n % divisor == 0:
            factors.append(divisor)
            n //= divisor
        divisor += 1
        if divisor * divisor > n and n > 1:  # what is left must itself be prime
            factors.append(n)
            break
    return factors


def option_prime():
    n = read_int("  Enter an integer >= 2: ", minimum=2)
    print(f"  {n} is {'a PRIME' if is_prime(n) else 'NOT a prime'} number.")

    factors = prime_factors(n)
    counts = {}                              # dict: prime -> exponent
    for f in factors:
        counts[f] = counts.get(f, 0) + 1
    parts = []
    for prime, power in counts.items():
        parts.append(f"{prime}^{power}" if power > 1 else str(prime))
    print(f"  Prime factors   : {factors}")
    print(f"  Factorisation   : {n} = {' x '.join(parts)}")


# --------------------------------------------------------------------------
# (b) Armstrong & Palindrome
# --------------------------------------------------------------------------
def is_armstrong(n):
    digits = str(n)                          # type casting int -> str
    power = len(digits)
    total = 0
    for ch in digits:
        total += int(ch) ** power            # str -> int, exponent operator
    return total == n


def is_palindrome(n):
    original, reversed_num = n, 0
    while n > 0:
        reversed_num = reversed_num * 10 + n % 10   # build reversed number
        n //= 10
    return original == reversed_num


def option_armstrong_palindrome():
    n = read_int("  Enter a non-negative integer: ", minimum=0)
    print(f"  Armstrong number : {'YES' if is_armstrong(n) else 'NO'}")
    print(f"  Palindrome       : {'YES' if is_palindrome(n) else 'NO'}")


# --------------------------------------------------------------------------
# (c) GCD / LCM using operators
# --------------------------------------------------------------------------
def gcd(a, b):
    while b != 0:                            # Euclid's algorithm
        a, b = b, a % b
    return a


def option_gcd_lcm():
    a = read_int("  Enter first positive integer : ", minimum=1)
    b = read_int("  Enter second positive integer: ", minimum=1)
    g = gcd(a, b)
    lcm = a * b // g                         # arithmetic operators: *, //
    print(f"  GCD({a}, {b}) = {g}")
    print(f"  LCM({a}, {b}) = {lcm}")
    print("  --- Operators demo ---")
    print(f"  a + b = {a + b}   a - b = {a - b}   a * b = {a * b}")
    print(f"  a / b = {a / b:.4f}  (type: {type(a / b).__name__})")
    print(f"  a // b = {a // b}  a % b = {a % b}  a ** 2 = {a ** 2}")
    print(f"  a > b: {a > b}   a == b: {a == b}   "
          f"both even: {a % 2 == 0 and b % 2 == 0}")


# --------------------------------------------------------------------------
# (d) Nested-loop numeric pyramid
# --------------------------------------------------------------------------
def option_pyramid():
    rows = read_int("  Number of rows (1-9): ", minimum=1, maximum=9)
    print()
    for i in range(1, rows + 1):             # outer loop -> one row at a time
        line = ""
        for _ in range(rows - i):            # inner loop 1 -> leading spaces
            line += " "
        for j in range(1, i + 1):            # inner loop 2 -> 1 .. i
            line += str(j)
        for j in range(i - 1, 0, -1):        # inner loop 3 -> i-1 .. 1
            line += str(j)
        print("  " + line)


# --------------------------------------------------------------------------
# Main menu
# --------------------------------------------------------------------------
MENU = """
==========================================
   NUMBER THEORY & PATTERN SUITE
==========================================
  1. Prime check & prime factors
  2. Armstrong & Palindrome verification
  3. GCD & LCM
  4. Numeric pyramid pattern
  5. (Reserved for a future option)
  0. Exit
------------------------------------------"""


def main():
    while True:
        print(MENU)
        raw_choice = input("Enter your choice (0-5): ").strip()

        try:
            choice = int(raw_choice)         # type casting + validation
        except ValueError:
            print("  [!] Invalid choice - please type a number from the menu.")
            continue                         # re-prompt the menu
        if choice < 0 or choice > 5:
            print("  [!] Choice out of range - pick between 0 and 5.")
            continue

        if choice == 0:
            print("Thank you! Exiting the program.")
            break                            # leave the while loop
        elif choice == 1:
            option_prime()
        elif choice == 2:
            option_armstrong_palindrome()
        elif choice == 3:
            option_gcd_lcm()
        elif choice == 4:
            option_pyramid()
        elif choice == 5:
            print("  [Future option] Coming soon...")
            pass                             # placeholder - add new feature later


if __name__ == "__main__":
    main()
