#Standard Output
print("Hello")

num = 2 #varialbe declare and assign
str = "Hello"
print("Delta: %d "%num)
print(type(num))
print(type(str))

print(f'hello {num}')

print("{2} Hello {0} World {1}!!".format("Neural",123,"Tech"))#positional argument

print("{org} Hello {num} World {name}!!".format(name="Neural",num=123,org="Tech"))#keyword argument

a = 1.3777
print("The value of a is %.3f"%a)

number = "123"
str1 = "NNN"
print(number + str1,type(number + str1))#string concat
