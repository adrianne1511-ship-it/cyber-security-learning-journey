sentence = input("Enter a sentence: ")

search_term = input("Enter a word to search for: ")

print("Count:", sentence.count(search_term))
print("Find:", sentence.find(search_term))
print("Starts with:", sentence.startswith(search_term))
print("Ends with:", sentence.endswith(search_term))

value = input("Enter a value: ")

print("Is alphabetic:", value.isalpha())
print("Is numeric:", value.isdigit())
print("Is alphanumeric:", value.isalnum())
print("Is whitespace:", value.isspace())
