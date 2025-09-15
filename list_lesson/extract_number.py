#extract only numbers from mixed data
#isdigit()
data = ["abc","34",12,None,56,"xyz"]
extract_numbers = [int(x) for x in data if str(x).isdigit()]
print(extract_numbers)

#filter short words from text
sentence = "Python list comprehensions make code cleaner"
short_words = [w for w in sentence.split() if len(w) <=4 ]
print(short_words)
