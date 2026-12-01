text = input("Enter a string of text: ")

print("Length of string:", len(text))

index = int(input("Enter an index: "))

result = text[:index] + "'" + text[index] + "'" + text[index + 1:]

print(result)

