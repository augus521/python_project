address_book = {"qwe" : "153_3567_8767", "ert" : "134_9870_9807", "asd" : "124_0987_8769"}
while True :
    input_number = int(input("What do you want to do?(1/2/3/4/5)"))

    if input_number == 1:
        print("You can add a contact")
        names = input("What is his name?")
        number = input("What is his phone number?")
        address_book[names] = number 

    elif input_number == 2 :
        print("You look for one's phone number.")
        name = input("What is his name?")
        if name in address_book:
            print(address_book[name])
        else :
            print("No such person.")

    elif input_number == 3:
        print("You can delete someone.")
        name = input("What is his name?")
        if name in address_book:
            del address_book[name]
        else:
            print("No such person.")

    elif input_number == 4 :
        print("You can look over all number.")
        print(address_book)

    elif input_number == 5 :
        print("You can quit this procedure, thank you for your use.")
        break