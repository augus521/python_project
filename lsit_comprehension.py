#列表推导式
even_number = [x for x in range(1, 101) if x % 2 == 0]
print(even_number)

#字典推导式
names = ["A", "B", "C"]
score = {name :66 for name in names}
print(score)

#集合推导式

number = {x for x in range(1,898) if x % 2 == 1}
print(number)