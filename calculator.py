# calculator.py

# Available operations stored in dictionary
ops = {
    '+': lambda a, b: a + b,
    '-': lambda a, b: a - b,
    '*': lambda a, b: a * b,
    '/': lambda a, b: a / b,
}

def main():
    print("Simple Calculator - type 'q' to quit")
    while True:
        op = input("Choose (+, -, *, /): ").strip()
        if op == 'q': break

        try:
            a = float(input("First number: "))
            b = float(input("Second number: "))
            result = ops[op](a, b)
            print("Result:", result)
        except ZeroDivisionError:
            print("❌ Cannot divide by zero")
        except KeyError:
            print("❌ Invalid operation")
        except ValueError:
            print("❌ Please enter numbers only")

if __name__ == "__main__":
    main()
