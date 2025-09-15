ls = [1,2,3,4,5]
data = int(input("Enter your input data : "))
found = False#flag
index = 0
while index < len(ls):
    if ls[index] == data:
       found = True
       break
    index+=1
if found:
    print(f'We found your data {ls[index]} at index:{index}')
else:
    ls.append(data)
    print(ls)