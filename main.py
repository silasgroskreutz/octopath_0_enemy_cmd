import sys

file_path = 'ascii-art.txt'
try:
    with open(file_path, 'r') as file:
        content = file.read()
        print(content)
except FileNotFoundError:
    print(f"File '{file_path}' not found.")
except Exception as e:
    print(f"An error occurred: {e}")   

print("Welcome to the Octopath Traveler CMD line enemy search \n" \
"I WILL INSERT INSTRUCTIONS AFTER I HAVE LOGIC WRITTEN OUT")