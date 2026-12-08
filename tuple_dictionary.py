#tuple元组
qwe = ("d","j", "d","c")
i = qwe.count("d")
o = qwe.index("d")
print(f"一共有{i}个d,第一个d出现在索引{o}")
print(qwe)

#dictionary字典
student = {"qwe" : 90, "qaz" : 89, "rty" : 44}
print(student["qwe"])
student["lkj"] = 78
del student["qaz"]
w = student.pop("rty")
print(f"This student score is so low :{w}")
for x, y in student.items():
    print(f"student {x}'s score is {y}")
for x in student.keys():
    print(f"We have student:{x}")
s = 0
for x in student.values():
    s = s + x
average_score = s/len(student)
print(f"The average score is :{average_score}")
