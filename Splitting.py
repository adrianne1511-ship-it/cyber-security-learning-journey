strMessage = "This is a good example of changing delimiters"

# 1. Change space to semicolon
print(strMessage.replace(" ", ";"))

# 2. Change space to comma
print(strMessage.replace(" ", ","))

# 3. Change space to pipe
print(strMessage.replace(" ", "|"))

strMessage = input("Enter a sentence: ")

strMessage = strMessage.replace("good", "great")
strMessage = strMessage.replace("bad", "perfect")

print("Modified sentence:", strMessage)