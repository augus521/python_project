def gcd(x, y):
    for a in range(min(x, y), 0, -1):
        if x % a == 0 and y % a == 0:
            return a


x = int(input("You can have the greatest commom divisor , the first number: "))
y = int(input("The second number: "))
print(gcd(x, y))