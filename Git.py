import json

# Sample data: a list of dictionaries representing users
users = [
    {"id": 1, "name": "Alice", "active": True},
    {"id": 2, "name": "Bob", "active": False},
    {"id": 3, "name": "Charlie", "active": True}
]

# Serialize users list to JSON string using dumps()
json_string = json.dumps(users, indent=4)
print("JSON string using dumps():")
print(json_string)

# Serialize users list and save it to a JSON file using dump()
with open("users.json", "w") as file:
    json.dump(users, file, indent=4)
print("\nData successfully saved to users.json")

# Load JSON string back to Python object for demonstration
users_from_string = json.loads(json_string)
print("\nLoaded data from JSON string:")
print(users_from_string)

# Load JSON data from file back to Python object for demonstration
with open("users.json", "r") as file:
    users_from_file = json.load(file)
print("\nLoaded data from JSON file:")
print(users_from_file)
