with open("lab3.txt", "w") as output_files:
    multiples_lines = [
        "Python File Handling\n",
        "Learning file methods in Python\n",
        "Practicing file operations with exceptions with exception handling\n",
    ]
    output_files.writelines(multiples_lines)

try:
    with open("lab3.txt", "a") as append_file:
        append_file.write("This is appended content.\n")
except OSError as e:
    print(f"OSError occurred while appending: {e}")
except ValueError as e:
    print(f"ValueError occurred while appending: {e}")

try:
    with open("lab3.txt", "r+") as file:
        file_descriptor = file.fileno()
        print(f"File descriptor: {file_descriptor}")

        print(f"Is file seekable? {file.seekable()}")

        file.seek(10)
        content_from_10th_char = file.read()
        print(f"Content from the 10th character: {content_from_10th_char}")

        file.truncate(50)

        file.flush()

        file.seek(0)
        truncated_content = file.read()
        print(f"Truncated content: {truncated_content}")

except OSError as e:
    print(f"OSError occurred during file operations: {e}")
except ValueError as e:
    print(f"ValueError occurred during file operations: {e}")
except Exception as e:
    print(f"An unexpected error occurred: {e}")