#square numbers from 0 to 9
squares = [x**2 for x in range(10)]
print(squares)

#get even numbers from 0 to 20
evens = [x for x in range(21) if x % 2 == 0]
print(evens)

#extract vowels from a string 
text = "Hello World"
#lower() upper()
vowels =[ch for ch in text if ch.lower() in "aeiou"]
print(vowels)

#convert words to uppercase or lowercase
words= ['python','is','fun']
upper_words = [w.upper() for w in words]
print(upper_words)

#extract first letters of each word
sentences = "List comprehensions are powerful"
# print(sentences.split())
#split
#[0]
first_letter = [word[0] for word in sentences.split()]
print(first_letter)