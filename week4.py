def modify_file_content(content):
    # Example modification: convert to uppercase
    return content.upper()

try:
    # Ask user for the filename to read
    filename = input("Enter the name of the file to read: ")

    # Try to open and read the file
    with open(filename, "r") as file:
        content = file.read()

    # Modify the content
    modified_content = modify_file_content(content)

    # Create a new file to write the modified content
    new_filename = "modified_" + filename
    with open(new_filename, "w") as new_file:
        new_file.write(modified_content)

    print(f"Modified content written to '{new_filename}' successfully.")

except FileNotFoundError:
    print("❌ Error: The file was not found.")
except IOError:
    print("❌ Error: Could not read or write the file.")
