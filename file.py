import os

# File name to work with
file_name = "sample.txt"

# 1. Opening files in different modes
print("1. Opening File in Write mode ('w'):")
file = open(file_name, "w")  # Creates file if not exists
file.write("Hello, this is a sample file.\n")
file.write("This file demonstrates file handling in Python.")
file.close()

# Open in append mode
print("\nOpening File in Append mode ('a'):")
file = open(file_name, "a")
file.write("\nAppending a new line.")
file.close()

# 2. Accessing File - Reading
print("\n2. Reading File Content:")
file = open(file_name, "r")
content = file.read()
print(content)
file.close()

# 3. Writing again - Overwrite
print("\nOverwriting content using write mode:")
file = open(file_name, "w")
file.write("This content has overwritten the previous text.")
file.close()

# 4. Closing file
# (Already shown above after each operation with file.close())

# 5. Renaming the file
new_file_name = "renamed_sample.txt"
print(f"\n4. Renaming file from {file_name} to {new_file_name}")
os.rename(file_name, new_file_name)

# 6. Deleting the file
print(f"\nDeleting file: {new_file_name}")
os.remove(new_file_name)

print("\n✅ File operations completed successfully.")
