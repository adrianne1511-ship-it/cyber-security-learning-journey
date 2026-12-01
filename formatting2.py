sentence = input("Enter a sentence: ")

print("Uppercase:", sentence.upper())
print("Lowercase:", sentence.lower())
print("Title Case:", sentence.title())

sentence = input("Enter a sentence: ")
character = input("Enter a character to split on: ")

result = sentence.split(character)

print(result)

sentence = input("Enter a sentence: ")
result = sentence.strip()

print(result)
