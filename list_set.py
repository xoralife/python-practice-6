# /////////////////////////// list //////////////////////

# ////////////////////// set //////////////////////
# set1 = {1, 2, 3, 4, 5}
# print(set1)

# //////////////////////////Access List Items///////////////////////////
# thislist = ["apple", "banana", "cherry"]
# user_input = input("Enter a fruit name: ")
# if user_input in thislist:
#     print(f"{user_input} is in the list.")
# thislist = ["apple", "banana", "cherry", "orange", "kiwi", "mango"]
# thislist[1:2] = ["blackcurrant", "water"]
# print(thislist)

students = [
    {
        "name":"John Doe",
        "age": 20,
        "grade": "A",
        "marks": {
            "math": 95,
            "science": 90,
            "english": 92
        }
    },
    {
        "name":"Jane Smith",
        "age": 22,
        "grade": "B",
        "marks": {
            "math": 85,
            "science": 88,
            "english": 90
        }
    }
]

# First student
s1 = students[0]
m1 = s1["marks"]

print("Name:", s1["name"])
print("Marks:")
print("math:", m1["math"])
print("science:", m1["science"])
print("english:", m1["english"])

avg1 = (m1["math"] + m1["science"] + m1["english"]) / 3
print("Average:", avg1)

print("-------------------")

# Second student
s2 = students[1]
m2 = s2["marks"]

print("Name:", s2["name"])
print("Marks:")
print("math:", m2["math"])
print("science:", m2["science"])
print("english:", m2["english"])

avg2 = (m2["math"] + m2["science"] + m2["english"]) / 3
print("Average:", avg2)