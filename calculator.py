def add(x, y): return x + y
def sub(x, y): return x - y
def mul(x, y): return x * y
def div(x, y): return x / y

while True:
    print("Choose operation: +, -, *, / or 'exit'")
    op = input("Enter operator: ")
    if op == 'exit': break
    x = float(input("Enter first number: "))
    y = float(input("Enter second number: "))

    if op == '+': print(add(x, y))
    elif op == '-': print(sub(x, y))
    elif op == '*': print(mul(x, y))
    elif op == '/': print(div(x, y))
    else: print("Invalid operation")