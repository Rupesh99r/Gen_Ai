#Capitalize words in a string
capitalize_words= lambda text: " ".join([word.capitalize() for word in text.split(" ")])
#Reverse a string
reverse_string= lambda text: text[::-1]
#Count words in a string
word_count= lambda text: len(text.split(" "))