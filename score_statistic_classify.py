#成绩统计
score = [67, 87 ,90, 98 ,68]
m = 0
for x in score:
    m = m +x
average_score = m/len(score)
if average_score >= 60:
    print("及格")
else:
    print("不及格")

print(f"总分：{m}, 平均分：{average_score}")

#成绩等级判定
score = int(input("What is your score?"))
if score >= 90:
    print ("A")
elif score >= 80:
    print("B")
elif score >= 60:
    print ("C")
else :
    print("Not pass!")
    