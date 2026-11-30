# LIST OPERATIONS
print("----- LIST OPERATIONS -----")

fruits = ["Apple", "Banana", "Mango"]
print("Original List:", fruits)

fruits.append("Orange")
print("After Append:", fruits)

fruits.insert(1, "Grapes")
print("After Insert:", fruits)

fruits.remove("Banana")
print("After Remove:", fruits)

fruits.sort()
print("After Sort:", fruits)

fruits.pop()
print("After Pop:", fruits)


# TUPLE OPERATIONS
print("\n----- TUPLE OPERATIONS -----")

numbers = (10, 20, 30, 20, 40)
print("Original Tuple:", numbers)

print("First Element:", numbers[0])
print("Tuple Count of 20:", numbers.count(20))
print("Index of 30:", numbers.index(30))
print("Tuple Length:", len(numbers))


# DICTIONARY OPERATIONS
print("\n----- DICTIONARY OPERATIONS -----")

student = {
    "Name": "Rahul",
    "Age": 18,
    "Marks": 85
}

print("Original Dictionary:", student)

student["City"] = "Pune"
print("After Adding Element:", student)

student["Marks"] = 90
print("After Updating Marks:", student)

student.pop("Age")
print("After Removing Age:", student)

print("Dictionary Keys:", student.keys())
print("Dictionary Values:", student.values())
print("Dictionary Items:", student.items())