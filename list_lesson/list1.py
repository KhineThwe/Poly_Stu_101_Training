ls = [1,2,3,4]
new_ls = ['toys','notebooks','sunglasses','grapes']
#0 1 2
#  -3 -2 -1

# print(len(ls))
# ls.append(5)#adding element to the end
# print(ls)

# ls.insert(2,6)#index,value
# print(ls)

# ls.clear()
# print(ls)

# ls.remove(4)
# print(ls)

# new_ls = ls.copy()
# print(f'New List : {new_ls}')

# print(f'Id of ls: {id(ls)} vs Id of new ls {id(new_ls)}')

# ls.pop(1)#no arg--> end and index
# print(f'After using pop function: {ls}')

# print(ls.index(3))

# print(ls[-1])

# print(ls[:2])
# print(ls[2:])

#extend another list
# ls.extend([5,6,7,8])
# print(ls)

#ls.sort()#default ---> ascending order
# ls.sort(reverse=True)#default ---> descending order
# print(ls)

def mySort(e):
    return len(e)

#sorted(new_ls,key=mySort)
ls.sort(reverse=True)
print(ls)

# new_ls.sort(key=mySort,reverse=True)
# print(new_ls)

# new_ls.reverse()
# print(new_ls)
#or
print(new_ls[::-1])

#list unpacking
a,b,*c,d = [11,22,33,44,55]
print(a,b,c,d)

