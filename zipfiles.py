
import zipfile
import os

# Ask the user for a zip file name
zip_file_name = input("Enter the zip file name: ")

# Open or create the zip file
with zipfile.ZipFile(zip_file_name, 'a') as zip_file:

    while True:
        # Ask for a file path
        filename = input("\nEnter a file path (or 'exit' to finish): ")

        # Stop if user enters exit
        if filename.lower() == "exit":
            break

        try:
            # Check if the file exists
            if os.path.isfile(filename):

                # Add file to zip
                zip_file.write(filename)
                print(f"Added {filename} to {zip_file_name}")

            else:
                print("File does not exist. Try again!")

        except Exception as error:
            print(f"An error occurred: {error}")
            print("Please enter another filename.")

print("\nZIP file completed!")
