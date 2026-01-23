import sys
import csv
import re

file_path = 'ascii-art.txt'
enemy_file = 'enemy_list.csv'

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

user_search = input("Enter exact enemy name you are searching for: ")

# with open(enemy_file, 'r') as file:
#     csv_reader = csv.reader(file)
#     header = next(csv_reader)  # Read the header row
#     for row in csv_reader:
#         print(row)  # Each row is a list

def search_column(csv_file, column_name, search_value):
    with open(csv_file, mode='r', newline='', encoding='utf-8') as file:
        reader = csv.DictReader(file)
        for row in reader:
            if row.get(column_name) == search_value:
                print(row)  # Print the entire matching row

# Only works for single exact search at the moment
#search_column(enemy_file, 'Name', user_search)

#Need to fix this to take user input and for pattern

def search_column(enemy_file, 'Name', pattern):
    # Compile the regex pattern for efficiency
    regex = re.compile(pattern, re.IGNORECASE)  # Case-insensitive search
    matching_rows = []

    with open(filename, 'r', newline='', encoding='utf-8') as csvfile:
        reader = csv.DictReader(csvfile)
        for row in reader:
            cell_value = row.get(column_name, '')
            if regex.search(cell_value):
                matching_rows.append(row)

    return matching_rows

