#列表
vip = ["qwe", "rty"]
vip.append("uiop")
vip.remove("qwe")
print(vip)
print(len(vip))
for x in vip:
    print(x)
if "uiop" in vip:
    print("True")

else:
    print("False")

print("uiop" in vip)