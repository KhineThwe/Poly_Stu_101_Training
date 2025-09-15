#Control Structure in python
#1.if
#2.elif ==> else if in other programming language

#operator logical op --> and or 
#relational op --> == != < > <= >= 
a = 10
b = 20
c = 30
d = 140

if (a>b) and (a>c) and (a>d):     
   largest_no = a
elif (b>a) and (b>c) and (b>d):
    largest_no = b
elif (c>a) and (c>b) and (c>d):
    largest_no = c
else:
    largest_no = d
print(f'Largest Number is : {largest_no}')

