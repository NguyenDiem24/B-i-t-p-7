# 1. Write python program:
# a) Convert two lists into a dictionary
keys = ['name', 'age', 'city']
values = ['lila', 24, 'HCM']
result = dict(zip(keys, values))
print("Dictionary from two lists:", result)

# b) Merge two Python dictionaries into one
dict1 = {'a': 1, 'b': 2}
dict2 = {'c': 3, 'd': 4}
merged_dict = dict1.copy()
merged_dict.update(dict2)
print("Merged dictionary:", merged_dict)

# c) Print the value of key ‘history’ from the below dict
sample_dict = {
    "class": {
        "student": {
            "name": "Mike",
            "marks": {
                "physics": 70,
                "history": 80
            }
        }
    }
}
history_mark = sample_dict["class"]["student"]["marks"]["history"]
print("History mark:", history_mark)


# d) Initialize dictionary with default values
keys = ['name', 'age', 'salary']
value = 'unknown'
dict = dict.fromkeys(keys, value)
print("Dictionary with default values:", dict)


# e) Create a dictionary by extracting the keys from a given dictionary
dict = {"name": "timi", "age": 25, "salary": 8000, "city": "hcm"}
extract = ["name", "salary"]
extracted = {key: dict[key] for key in extract}
print("Extracted dictionary:", extracted)


# f) Delete a list of keys from a dictionary
dict = {"name": "MAI", "age": 20, "salary": 14000, "city": "Sai Gon"}
remove = ["age", "city"]
for key in remove:
    dict.pop(key, None)
print("Dictionary after removing keys:", dict)


# g) Check if a value exists in a dictionary
dict = {"name": "NGUYEN", "age": 30, "city": "HN"}
check = "NGUYEN"
exists = check in dict.values()
print("Value exists:", exists)


# h) Rename key of a dictionary
dict = {"name": "phong", "age": 25, "salary": 8000}
old_key, new_key = "salary", "monthly_salary"
dict[new_key] = dict.pop(old_key)
print("Dictionary after renaming key:", dict)



# i) Get the key of a minimum value from the following dictionary
dict = {'Lily': 82, 'Mai': 65, 'Hung': 75}
min_key = min(dict, key=dict.get)
print("Key with minimum value:", min_key)

# j) Change value of a key in a nested dictionary
sample_dict = {
    'emp1': {'name': 'John', 'salary': 7500},
    'emp2': {'name': 'Emma', 'salary': 8000},
    'emp3': {'name': 'Brad', 'salary': 500}
}
sample_dict['emp3']['salary'] = 8500
print("Dictionary after changing value:", sample_dict)

# 2. Write a Python program that counts the number of times characters appear in a text paragraph.
def count_chars(text):
    char_count = {}
    for char in text.lower():
        if char.isalpha():
            char_count[char] = char_count.get(char, 0) + 1
    return char_count

paragraph = "Python is a powerful programming language."
result = count_chars(paragraph)

print("Character frequency:")
for char, count in sorted(result.items()):
    print(f"'{char}': {count}")


# 3. Write a program using a dictionary containing keys starting from 1 and values containing prime numbers less than a value N.
def is_prime(n):
    return n > 1 and all(n % i != 0 for i in range(2, int(n**0.5) + 1))

def prime_dict(N):
    primes = [num for num in range(2, N) if is_prime(num)]
    return {i+1: primes[i] for i in range(len(primes))}

N = 20
primes = prime_dict(N)

print(f"Primes less than {N}:")
for k, v in primes.items():
    print(f"{k}: {v}")


# Bài 2:
# Restructuring the company data: Suppose you have a dictionary that contains information about employees at a company. Each employee is identified by an ID number, and their information includes their name, department, and salary. You want to create a nested dictionary that groups employees by department so that you can easily see the names and salaries of all employees in each department.
# Write a Python program that when given a dictionary, employees, outputs a nested dictionary, dept_employees, which groups employees by department.

import json

employees = {
    1001: {"name": "Alice", "department": "Engineering", "salary": 75000},
    1002: {"name": "Bob", "department": "Sales", "salary": 50000},
    1003: {"name": "Charlie", "department": "Engineering", "salary": 80000},
    1004: {"name": "Dave", "department": "Marketing", "salary": 60000},
    1005: {"name": "Eve", "department": "Sales", "salary": 55000}
}

dept_employees = {}
for emp_id, info in employees.items():
    dept = info["department"]
    if dept not in dept_employees:
        dept_employees[dept] = {}
    dept_employees[dept][emp_id] = {"name": info["name"], "salary": info["salary"]}

print(json.dumps(dept_employees, indent=2))