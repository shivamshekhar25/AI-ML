#Q1


# # Step 1: Open file in write mode
# f = open("names.txt", "w")

# # Step 2: Take 5 names from user
# for i in range(5):
#     name = input("Enter your name: ")

#     # Write each name in a new line
#     f.write(name + "\n")

# # Step 3: Close the file
# f.close()

# # Step 4: Open the same file in read mode
# f = open("names.txt", "r")

# # Step 5: Read and print all names
# data = f.read()
# print("\nAll Names:")
# print(data)

# # Step 6: Close the file
# f.close()




#Q2



# # Step 1: Open file in append mode
# f = open("log.txt", "a")

# # Step 2: Add a new log entry
# f.write("Program run successfully\n")

# # Step 3: Close the file
# f.close()

# # Step 4: Open file in read mode
# f = open("log.txt", "r")

# # Step 5: Read all logs
# data = f.read()

# # Step 6: Print all logs
# print("All Logs:")
# print(data)

# # Step 7: Close the file
# f.close()



#Q3


# Original list
numbers = [5, 10, 15, 20, 25]

# List comprehension
new_list = [x for x in numbers if x > 15]

# Print new list
print(new_list)



#Q4


import json

# Step 1: Create dictionary of 3 cities
cities = {
    "Delhi": 32000000,
    "Mumbai": 21000000,
    "Patna": 2500000
}

# Step 2: Save dictionary in JSON file
with open("cities.json", "w") as f:
    json.dump(cities, f, indent=4)

# Step 3: Open JSON file in read mode
with open("cities.json", "r") as f:
    data = json.load(f)

# Step 4: Print each city and population
print("Cities and Population:")

for city, population in data.items():
    print(city, ":", population)

# Step 5: Ask user for new city and population
new_city = input("Enter new city: ")
new_population = int(input("Enter population: "))

# Step 6: Update dictionary
data[new_city] = new_population

# Step 7: Save updated data in JSON file
with open("cities.json", "w") as f:
    json.dump(data, f, indent=4)

print("JSON file updated successfully!")

# Step 8: Print updated data
print("Updated Cities:")

for city, population in data.items():
    print(city, ":", population)



#Q5


# Step 1: Use try block
try:

    # Step 2: Open file in read mode
    f = open("data.txt", "r")

    # Step 3: Read file data
    data = f.read()

    # Step 4: Print data
    print(data)

    # Step 5: Close file
    f.close()

# Step 6: Handle file not found exception
except FileNotFoundError:
    print("File not found!")


