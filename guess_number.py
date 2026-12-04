#猜数字游戏
number = int(input("猜测一个数字,1-10"))
count = 0
while True:
    if number == 5:
        count = count +1
        break
    elif number  < 5:
        print("小了")
    elif number > 5 :
        print("大了")
    count = count + 1 
    number = int(input("猜测一个数字,1-10"))
print("You are genius!")
print(f"你一共猜了{count}次")
