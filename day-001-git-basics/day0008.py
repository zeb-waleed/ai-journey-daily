# list=["apple","mango","cherry"]
# print(list)
# list.append("orange")
# print(list)
# list.insert(1,"kiwi")
# print(list)
# list.remove("kiwi")
# print(list)
# print(list.pop())
# print("apple" in list)
# print(list[0:3])
# print(list)
# y=list
# y.append(4)
# print(list)
# print(y)
# print(list is y)


# c=list.copy()
# c.append(4)
# print(list)
# print(c)
# print(list is c)

import copy
list=[[1,2] ,[3,4]]
b=list.copy()
b[0].append(7)
print(b)
