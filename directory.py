
import os

# Ask the user for a directory path
directory = input("Enter a directory path: ")

# Check if the directory exists
if os.path.isdir(directory):

    # Display directory and file structure
    for root, dirs, files in os.walk(directory):
        print(f"\nDirectory: {root}")

        for dir_name in dirs:
            print(f"  Folder: {dir_name}")

        for file_name in files:
            print(f"  File: {file_name}")

    # Ask if the user wants file details
    choice = input("\nDo you want to display details of a specific file? (y/n): ")

    if choice.lower() == "y":
        filename = input("Enter the filename: ")

        filepath = os.path.join(directory, filename)

        if os.path.isfile(filepath):
            details = os.stat(filepath)

            print("\nFile details:")
            print(f"Size: {details.st_size} bytes")
            print(f"Last modified: {details.st_mtime}")
            print(f"Last accessed: {details.st_atime}")
            print(f"Created (metadata change on Unix): {details.st_ctime}")

        else:
            print("File not found!")

    elif choice.lower() == "n":
        print("Goodbye!")

    else:
        print("Invalid choice!")

else:
    print("Directory does not exist!")
