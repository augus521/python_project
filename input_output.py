#输入输出
name = input("What is your name?")
age = input("How old are you?")
girlfriend = input("Do you have girlfriend? Yes or No")
if girlfriend == "Yes":
        girlfriend = "You are my brother!"
else :
        girlfriend = "You not my brother"
print (f"Hello {name}, oh you are {age}, oh my god {girlfriend}")

future_age = int(age) + 5
print (f"You are {future_age} five years later.")
