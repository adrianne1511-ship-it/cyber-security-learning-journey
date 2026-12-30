import os

name = input("Enter directory name:")
os.makedirs(name, exist_ok=True)

import shutil

source = input("Enter the file path you want to copy:")
destination = os.path.join(name, os.path.basename(source))
shutil.copy2(source, destination)

if os.path.isfile(source):
    shutil.copy2(source, destination)

    if os.path.exists(destination):
        print(f"File copied successfully to {destination}")
    else:
        print("File copy failed.")
else:
    print("Source file does not exist!")

import datetime

creation_time = os.path.getctime(destination)
print(f"File creation time: {datetime.datetime.fromtimestamp(creation_time)}")

creation_date = datetime.datetime.fromtimestamp(creation_time).strftime("%Y-%m-%d")

print(creation_date)

filename = "notes.txt"

name, extension = os.path.splitext(filename)

print(name)       # notes
print(extension)  # .txt

new_filename = f"{name}_{creation_date}{extension}"
print(new_filename)  # notes_2026-12-21.txt

destination = os.path.join(directory_name, new_filename)
shutil.copy2(source, destination)



