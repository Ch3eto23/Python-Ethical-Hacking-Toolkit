
# File Hasher
# Finds the SHA-256 hash of a file.

import hashlib
import os


def file_hasher():

    print("\n===== FILE HASHER =====")

    # Ask for a file
    while True:
        file_path = input("Enter file path: ").strip()

        # Check if the file exists
        if os.path.isfile(file_path):
            break
        else:
            print("File not found. Try again.")

    # Read the file and find its hash
    try:
        with open(file_path, "rb") as file:
            file_data = file.read()

        file_hash = hashlib.sha256(file_data).hexdigest()

        print("\nFile Hash:")
        print(file_hash)

    except OSError:
        print("Could not read the file.")


# Start the tool
if __name__ == "__main__":
    file_hasher()
