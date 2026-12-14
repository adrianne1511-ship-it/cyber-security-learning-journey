
# Open the text file and read its contents
file = open("myfile.txt", "a+")
file.seek(0)

print("Current contents of the file:")
print(file.read())

# Ask the user to enter values
while True:
    value = input("\nEnter a value (or type 'stop' to finish): ")

    if value.lower() == "stop":
        break

    # Append the value to the file
    file.write(value + "\n")

print("\nAll values have been saved!")

file.close()
