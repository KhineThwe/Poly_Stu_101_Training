mylist = ['phone','laptop','tablet']
newlist = []
# for x in mylist:
#     if 'phone' in mylist:
#         newlist.append(x)

#list comprehension
#newlist = [x for x in mylist if 'phone' in mylist]
#print(newlist)

#syntax
#newlist = [expression for item in iterable if condition == True]

#other eg
mynewList = range(5)
# for x in mynewList:# 0 1 2 3 4
#     if 4 in mynewList:
#         newlist.append(x)
# print(newlist)

newlist = [x for x in mynewList if 4 in mynewList]
print(newlist)

    