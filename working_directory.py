import os

current_directory = os.getcwd()
print("Current working directory:", current_directory)

new_directory = os.path.join(current_directory, "new_folder")

# Create the folder if it doesn't exist
os.makedirs(new_directory, exist_ok=True)

# Change directory
os.chdir(new_directory)

print("New working directory:", os.getcwd())


import os

# Create a test file
with open("test.txt", "w") as file:
    file.write("Hello Python!")

# Get current directory
current_directory = os.getcwd()

# List all items
files = os.listdir(current_directory)

print("Files in current working directory:")

for file in files:
    print(file)
