# ============================================================
# APPDAET Week 6 - Functions (Complete Demo Program)
# Joaquin Baltazar
# Covers: define & call, parameters/arguments, return values,
# single-block vs function-based, Daily Stock Market code-along,
# test cases, and the four common pitfalls.
# ============================================================


# ------------------------------------------------------------
# LESSON 1: Define and Call a Function
# A function does not run until it is called.
# ------------------------------------------------------------
def show_welcome():
    print("Welcome to the Daily Stock Analyzer!")


def lesson_1_define_and_call():
    print("\n=== LESSON 1: Define and Call a Function ===")
    print("Defining a function alone prints nothing...")
    print("Now calling show_welcome():")
    show_welcome()  # <- this line actually runs the function


# ------------------------------------------------------------
# LESSON 2: Parameters and Arguments
# Parameter = placeholder (empty box)
# Argument  = actual value passed in the call
# ------------------------------------------------------------
def show_stock(stock_name):  # stock_name is the PARAMETER
    print("Stock:", stock_name)


def lesson_2_parameters_and_arguments():
    print("\n=== LESSON 2: Parameters and Arguments ===")
    show_stock("ABC Corporation")  # "ABC Corporation" is the ARGUMENT
    show_stock("XYZ Holdings")     # same function, new value


# ------------------------------------------------------------
# LESSON 3: Return Values
# print() shows a value; return sends a value back.
# ------------------------------------------------------------
def calculate_change(open_price, close_price):
    change = close_price - open_price
    return change


def lesson_3_return_values():
    print("\n=== LESSON 3: Return Values ===")
    result = calculate_change(100, 105)  # store the returned value
    print("Price Change:", result)
    print("Reuse the result:", result * 2, "(result doubled)")


# ------------------------------------------------------------
# LESSON 4: Single-Block Program (the "before" version)
# Works, but input, calculation, decision, and output are mixed.
# ------------------------------------------------------------
def lesson_4_single_block():
    print("\n=== LESSON 4: Single-Block Program ===")
    stock_name = input("Enter stock name: ")
    open_price = float(input("Enter opening price: "))
    close_price = float(input("Enter closing price: "))

    change = close_price - open_price
    percent_change = (change / open_price) * 100

    if change > 0:
        status = "GAIN"
    elif change < 0:
        status = "LOSS"
    else:
        status = "NO CHANGE"

    print("Stock:", stock_name)
    print("Change:", change)
    print("Percent Change:", percent_change, "%")
    print("Status:", status)


# ------------------------------------------------------------
# LESSON 5: Function-Based Program (the "after" version)
# DAILY STOCK MARKET CODE-ALONG
# ------------------------------------------------------------

# Part 1: Calculate values (functions return numbers)
def calculate_percent_change(open_price, close_price):
    change = close_price - open_price
    return (change / open_price) * 100


# (calculate_change() is defined in Lesson 3 and reused here)

# Part 2: Reuse Week 5 control statements inside a function
def get_market_status(change):
    if change > 0:
        return "GAIN"
    elif change < 0:
        return "LOSS"
    else:
        return "NO CHANGE"


# Part 3: Display function
def display_summary(stock_name, open_price, close_price,
                    change, percent_change, status):
    print()
    print("DAILY STOCK SUMMARY")
    print("Stock:", stock_name)
    print("Open Price:", open_price)
    print("Close Price:", close_price)
    print("Price Change:", change)
    print("Percent Change:", percent_change, "%")
    print("Status:", status)


def lesson_5_function_based_program():
    print("\n=== LESSON 5: Daily Stock Market Code-Along ===")
    print("(Sample prices only - no live API, not real market data)")

    stock_name = input("Enter stock name: ")
    open_price = float(input("Enter opening price: "))
    close_price = float(input("Enter closing price: "))

    # The main program reads like a plan
    change = calculate_change(open_price, close_price)
    percent_change = calculate_percent_change(open_price, close_price)
    status = get_market_status(change)

    display_summary(stock_name, open_price, close_price,
                    change, percent_change, status)


# ------------------------------------------------------------
# LESSON 6: Test the Program
# Use simple cases to check every branch and calculation.
# ------------------------------------------------------------
def lesson_6_test_cases():
    print("\n=== LESSON 6: Test the Program ===")
    test_cases = [
        ("A", 100.00, 105.00, "GAIN"),
        ("B", 100.00, 95.00, "LOSS"),
        ("C", 100.00, 100.00, "NO CHANGE"),
    ]

    for case, open_price, close_price, expected in test_cases:
        change = calculate_change(open_price, close_price)
        percent_change = calculate_percent_change(open_price, close_price)
        status = get_market_status(change)
        result = "PASS" if status == expected else "FAIL"
        print(f"Case {case}: open={open_price}, close={close_price}, "
              f"change={change}, percent={percent_change}%, "
              f"status={status} (expected {expected}) -> {result}")


# ------------------------------------------------------------
# LESSON 7: Common Pitfalls
# ------------------------------------------------------------

# Pitfall 3 helper: print-only function (returns None)
def calculate_change_print_only(open_price, close_price):
    change = close_price - open_price
    print(change)  # shows it, but does NOT send it back


# Pitfall 4 helper: one giant function doing everything
def analyze_stock_giant():
    stock_name = input("Stock: ")
    open_price = float(input("Open: "))
    close_price = float(input("Close: "))
    change = close_price - open_price
    if change > 0:
        status = "GAIN"
    else:
        status = "LOSS"
    print(stock_name, change, status)


def lesson_7_pitfalls():
    print("\n=== LESSON 7: Common Pitfalls ===")

    print("\nPitfall 1: Defining a function but never calling it")
    print("  def show_welcome(): ...  -> nothing prints until you write show_welcome()")
    print("  Fix: always call it:")
    show_welcome()

    print("\nPitfall 2: Confusing parameters with arguments")
    print("  Parameter = stock_name (placeholder in the def line)")
    print('  Argument  = "ABC Corporation" (actual value in the call)')
    show_stock("ABC Corporation")

    print("\nPitfall 3: Using print() when return is needed")
    print("  Print-only version:")
    result = calculate_change_print_only(100, 105)
    print("  Result:", result, "<- None, because nothing was returned")
    print("  Return version:")
    result = calculate_change(100, 105)
    print("  Result:", result, "<- 5, the value can be reused")

    print("\nPitfall 4: One giant function that does everything")
    print("  analyze_stock_giant() mixes input, math, decision, and output.")
    print("  Better: split into calculate_change(), get_market_status(),")
    print("  and display_summary(), each with one clear job.")
    print("  Test: if the name needs 'and' to describe it, it does too much.")


# ------------------------------------------------------------
# LESSON 8: Exit Check (review questions)
# ------------------------------------------------------------
def lesson_8_exit_check():
    print("\n=== LESSON 8: Exit Check ===")
    print("1. What does def do?")
    print("   -> It defines (creates) a function; it does not run it.")
    print("2. What line actually runs a function?")
    print("   -> The function call, e.g. show_welcome().")
    print("3. When do we use parameters?")
    print("   -> When the function needs values sent in from the caller.")
    print("4. Why return instead of print()?")
    print("   -> return sends a value back so the program can reuse it.")
    print("\nTakeaway: Functions divide a program into small, understandable,")
    print("reusable responsibilities.")


# ------------------------------------------------------------
# MAIN PROGRAM: menu that runs each lesson
# ------------------------------------------------------------
def main():
    while True:
        print("\n==============================")
        print(" WEEK 6 - FUNCTIONS DEMO MENU")
        print("==============================")
        print("1 - Define and Call a Function")
        print("2 - Parameters and Arguments")
        print("3 - Return Values")
        print("4 - Single-Block Program (before)")
        print("5 - Function-Based Stock Program (after)")
        print("6 - Test Cases (Gain / Loss / No Change)")
        print("7 - Common Pitfalls")
        print("8 - Exit Check")
        print("9 - Run all lessons that need no input (1, 2, 3, 6, 7, 8)")
        print("0 - Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            lesson_1_define_and_call()
        elif choice == "2":
            lesson_2_parameters_and_arguments()
        elif choice == "3":
            lesson_3_return_values()
        elif choice == "4":
            lesson_4_single_block()
        elif choice == "5":
            lesson_5_function_based_program()
        elif choice == "6":
            lesson_6_test_cases()
        elif choice == "7":
            lesson_7_pitfalls()
        elif choice == "8":
            lesson_8_exit_check()
        elif choice == "9":
            lesson_1_define_and_call()
            lesson_2_parameters_and_arguments()
            lesson_3_return_values()
            lesson_6_test_cases()
            lesson_7_pitfalls()
            lesson_8_exit_check()
        elif choice == "0":
            print("Goodbye!")
            break
        else:
            print("Invalid choice.")


main()
