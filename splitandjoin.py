text = input("Enter a sentence: ")

character = input("Enter a character to split on: ")
split_text = text.split(character)

separator = input("Enter text to re-combine the string: ")
result = separator.join(split_text)

print("Re-combined string:", result)
