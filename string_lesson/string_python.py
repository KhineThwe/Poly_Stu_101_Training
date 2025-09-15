message = """
   Python is powerful language for Data Science,
   Machine Learning and Data Analysis
"""
print(message)

new_string = "Python Programming"
print(new_string[:6])
print(new_string[:-2])

str1 = "Hello, world!"
str2 = "I love Python"
str3 = "Hello, world!"

print(str1 == str2)
print(str1 == str3)

print(str1 + " " +str2)#join
print(len(str1))

#membership op --> in,not in
print('w' in str1)
print('w' not in str1)


#python string's method
#upper()
#lower()
#strip()
#split()
#isdigit()
#replace(old,new)
#find() #found --> index no #not found --> -1
#isdecimal()
#islower() , isupper()
#startswith() #True or False
text = "bat ball"
replaced_text = text.replace('ba','ro')
print(replaced_text)
print(text.find('cow'))
print(text.startswith("cow"))