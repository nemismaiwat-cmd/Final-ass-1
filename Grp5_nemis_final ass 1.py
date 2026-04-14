tasks = ["wake up", "eat breakfast", "study", "exercise", "sleep"]


tasks.append("do homework")


tasks.remove("exercise")


tasks.sort()

print("Updated List:", tasks)



fruits = ("apple", "banana", "mango", "grapes", "orange")

print("\nOriginal Tuple:", fruits)


try:
    fruits[0] = "pineapple"
except TypeError:
    print("Error: Tuples are immutable, cannot be changed.")



numbers = {1, 2, 3, 4, 5}


numbers.add(6)


numbers.remove(2)

print("\nUpdated Set:", numbers)



student = {
    "name": "Nemis",
    "age": 20,
    "course": "IT"
}


student["grade"] = "A"


student["age"] = 21


print("\nDictionary Keys:", student.keys())
