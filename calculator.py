def add(a, b):
    return a + b


if __name__ == "__main__":
    x = float(input("Enter first number: ") or 0)
    y = float(input("Enter second number: ") or 0)
    print("Result:", add(x, y))
