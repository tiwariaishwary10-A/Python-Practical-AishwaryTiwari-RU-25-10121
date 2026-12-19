# Name        : Aishwary Tiwari
# Roll Number : Your Roll No
# Unit        : 2 - Python Collections, Modules & Functions
# Question No : 2.2 - Functional Data Pipeline & Recursive Toolkit
#
# Concepts    : functions, default / keyword arguments, local vs global scope,
#               lambda, map(), filter(), recursion
"""Menu-driven utility: recursion, argument styles, scope and a data pipeline."""

# --------------------------------------------------------------------------
# GLOBAL variables (module level)
# --------------------------------------------------------------------------
APP_NAME = "Functional Toolkit"
level = "global"                 # used to demonstrate shadowing
total_operations = 0             # counts every function executed


def track_operation():
    """Increment the GLOBAL counter (needs the `global` keyword to rebind it)."""
    global total_operations
    total_operations += 1


# --------------------------------------------------------------------------
# Input helpers
# --------------------------------------------------------------------------
def read_int(prompt, minimum, maximum):
    while True:
        try:
            value = int(input(prompt).strip())
        except ValueError:
            print("  [!] Please enter a whole number.")
            continue
        if not minimum <= value <= maximum:
            print(f"  [!] Enter a number between {minimum} and {maximum}.")
            continue
        return value


def parse_number(token):
    """'5' -> 5 (int) ; '5.5' -> 5.5 (float) ; otherwise ValueError."""
    try:
        return int(token)
    except ValueError:
        return float(token)


def read_number_list(prompt):
    while True:
        tokens = input(prompt).replace(",", " ").split()
        if not tokens:
            print("  [!] Enter at least one number.")
            continue
        try:
            return [parse_number(t) for t in tokens]
        except ValueError:
            print("  [!] Only numbers are allowed (e.g. 4 -3 7.5 10).")


# --------------------------------------------------------------------------
# (a) Recursive functions
# --------------------------------------------------------------------------
def fibonacci(n):
    """n-th Fibonacci number (fib(0)=0, fib(1)=1)."""
    track_operation()
    if n < 2:                                    # base case
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)   # recursive case


def factorial(n):
    track_operation()
    if n <= 1:
        return 1
    return n * factorial(n - 1)


def list_sum(numbers):
    """Recursive sum: first element + sum of the rest."""
    track_operation()
    if not numbers:
        return 0
    return numbers[0] + list_sum(numbers[1:])


def binary_search(arr, target, low=0, high=None):
    """Recursive binary search on a SORTED list. Returns index or -1."""
    track_operation()
    if high is None:
        high = len(arr) - 1
    if low > high:
        return -1
    mid = (low + high) // 2
    if arr[mid] == target:
        return mid
    if arr[mid] < target:
        return binary_search(arr, target, mid + 1, high)
    return binary_search(arr, target, low, mid - 1)


# --------------------------------------------------------------------------
# (b) Default args, keyword args, local vs global scope
# --------------------------------------------------------------------------
def calculate_price(base_price, tax_rate=18, discount=0, currency="Rs."):
    """tax_rate, discount and currency have DEFAULT values."""
    track_operation()
    discounted = base_price * (1 - discount / 100)
    final = discounted * (1 + tax_rate / 100)
    return f"{currency} {final:,.2f}"


def make_counter():
    """Closure demo: `nonlocal` rebinds a variable of the enclosing function."""
    count = 0

    def increment():
        nonlocal count
        count += 1
        return count
    return increment


def scope_demo():
    global level
    track_operation()
    print("  --- default & keyword arguments ---")
    print(f"  calculate_price(1000)                      -> {calculate_price(1000)}")
    print(f"  calculate_price(1000, 12)                  -> {calculate_price(1000, 12)}")
    print(f"  calculate_price(1000, discount=10)         -> {calculate_price(1000, discount=10)}")
    print("  calculate_price(discount=5, base_price=2000, currency='INR')")
    print(f"                                             -> "
          f"{calculate_price(discount=5, base_price=2000, currency='INR')}")

    print("\n  --- local vs global scope ---")

    def shadow():                      # LOCAL variable with the same name as a global
        level = "local"
        print(f"  inside shadow()   : level = '{level}'   (local copy)")

    def modify_global():
        global level                   # rebinds the GLOBAL variable
        level = "global (modified)"
        print(f"  inside modify_global(): level = '{level}'")

    print(f"  before            : level = '{level}'")
    shadow()
    print(f"  after shadow()    : level = '{level}'   <- global unchanged")
    modify_global()
    print(f"  after modify_global(): level = '{level}'   <- global changed")
    level = "global"                   # reset for the next demo run

    def local_only():
        secret = 42                    # exists only while the function runs
        return secret
    local_only()
    try:
        print(secret)                  # not defined here -> NameError
    except NameError as err:
        print(f"  outside function  : NameError -> {err}")

    counter = make_counter()
    counter()
    counter()
    print(f"  nonlocal closure counter after 3 calls -> {counter()}")
    print(f"\n  GLOBAL total_operations so far: {total_operations}")


# --------------------------------------------------------------------------
# (c) Data-transformation pipeline: lambda + filter() + map()
# --------------------------------------------------------------------------
def pipeline_demo():
    track_operation()
    data = read_number_list("  Enter numbers separated by spaces/commas: ")
    discount_pct = 10
    raw = input("  Discount % to apply (press Enter for default 10): ").strip()
    if raw:
        try:
            discount_pct = float(raw)
        except ValueError:
            print("  [!] Invalid discount, using 10%.")

    print(f"\n  Original data          : {data}")

    cleaned = list(filter(lambda x: x >= 0, data))                    # drop negatives
    print(f"  1. filter  (no negatives): {cleaned}")

    evens = list(filter(lambda x: x % 2 == 0, cleaned))               # keep evens
    print(f"  2. filter  (evens only)  : {evens}")

    discounted = list(map(lambda x: round(x * (1 - discount_pct / 100), 2), cleaned))
    print(f"  3. map     ({discount_pct:g}% discount): {discounted}")

    squared = list(map(lambda x: x ** 2, cleaned))
    print(f"  4. map     (squared)     : {squared}")

    # chained pipeline in one expression: evens -> squared
    chained = list(map(lambda x: x ** 2, filter(lambda x: x % 2 == 0, cleaned)))
    print(f"  5. chained (evens squared): {chained}")


# --------------------------------------------------------------------------
# Menu
# --------------------------------------------------------------------------
MENU = f"""
==========================================
  {APP_NAME.upper()}
==========================================
  1. Fibonacci series (recursive)
  2. Factorial (recursive)
  3. Sum of a list (recursive)
  4. Binary search (recursive)
  5. Default/keyword args & local-vs-global scope
  6. Data pipeline (lambda + filter + map)
  7. Show total operations executed
  0. Exit
------------------------------------------"""


def main():
    while True:
        print(MENU)
        choice = input("Choice: ").strip()

        if choice == "1":
            n = read_int("  How many terms (1-25)? ", 1, 25)
            series = [fibonacci(i) for i in range(n)]
            print(f"  Fibonacci series: {series}")

        elif choice == "2":
            n = read_int("  Enter n (0-500): ", 0, 500)
            print(f"  {n}! = {factorial(n)}")

        elif choice == "3":
            nums = read_number_list("  Enter numbers: ")
            print(f"  Recursive sum of {nums} = {list_sum(nums)}")

        elif choice == "4":
            nums = sorted(read_number_list("  Enter numbers: "))
            print(f"  Sorted list: {nums}")
            try:
                target = parse_number(input("  Search for: ").strip())
            except ValueError:
                print("  [!] Target must be a number.")
                continue
            index = binary_search(nums, target)
            if index == -1:
                print(f"  {target} not found.")
            else:
                print(f"  {target} found at index {index}.")

        elif choice == "5":
            scope_demo()

        elif choice == "6":
            pipeline_demo()

        elif choice == "7":
            print(f"  Total operations executed so far: {total_operations}")

        elif choice == "0":
            print(f"Exiting. Total operations executed: {total_operations}")
            break
        else:
            print("  [!] Invalid choice.")


if __name__ == "__main__":
    main()
