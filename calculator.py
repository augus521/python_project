def add(x, y):
    return x + y

def subtract(x, y):
    return x - y

def multiply(x, y):
    return x * y

def divide(x, y):
    if y != 0 :
        return x / y
    else :
        return "y can't = 0"

def calculate(x , y ,method = "add" ):
    if method == "add" :
        return add(x, y)
    elif method == "subtract":
        return subtract(x, y)
    elif method == "multiply":
        return multiply(x, y)
    elif method == "divide":
        return divide(x, y)

x = int(input("First number: "))
y = int(input("Second number: "))
method = input("Which calculate did you need? ") or "add"
print(calculate(x, y, method))