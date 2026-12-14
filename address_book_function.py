address_book = {"qwe" : "123_0987_9808", "rty" : "145_9875_7684", "yui" : "135_9806_6754"}

def add_connect(name, number):
    address_book[name] = number

def find_connect(name):
    if name in address_book.keys():
        print(address_book[name])
    else :
        print("Didn't have this persion.")

def delete_connect(name):
    if name in address_book.keys():
        del address_book[name]
    else :
        print("Didn't have this persion.")

def show_connect():
    print(address_book)

while True:
    method = input("What do you want to do? add/find/delete/show/break ")
    if method == "find" or method == "delete":
        name = input("What is his name?")
        if method == "find":
            find_connect(name)
        else:
            delete_connect(name)
    elif method == "add":
        name = input("What is his name?")
        number = input("What is his number?")
        add_connect(name, number)
    elif method == "show":
        show_connect()
    elif method == "break":
        break