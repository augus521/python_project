#元组变量*args  字典变量**kwargs

def sum_all(*args):
    total = 0
    for x in args :
        total = total + x 
    return total

def print_info (**kwargs):
    for key, value in kwargs.items():
        print(f"{key} : {value}")

print(sum_all(1, 3, 4, 6))
print_info(asd = 2, wer = 4)


x = 0
def increment():
    global x
    x = x + 1
    return x 

print(increment())
print(increment())
print(increment())