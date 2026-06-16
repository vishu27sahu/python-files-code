d1={
    "Fname":"Vasundhara",
    "Lname": "Chaturvedi",
    "Age":33
}#will print key value pair but with unique key
print(d1)
print(d1["Age"])#will print value of age
d1["Location"]="Pune" #Adding to dictionary
print(d1)
del d1["Age"] #delete the age
print(d1)
d1["Lname"]="Uncodemy" #this will update the Lname
print(d1)



# Exercise 1: Basic Dictionary Operations
d1={
    "Fname":"Vasundhara",
    "Lname": "Chaturvedi",
    "Age":33
}#will print key value pair but with unique key
print(d1)
print(d1["Age"])
d1["Location"]="Pune"
print(d1)
del d1["Age"]
print(d1)
d1["Lname"]="Uncodemy"
print(d1)

# Exercise 2: Dictionary Operations
d1={
    "Fname":"Vasundhara",
    "Lname": "Chaturvedi",
    "Age":33,
    "Location":"Pune"
}
s1=d1.get("Lname")
print("Get method to get value of particular key:",s1)
s2=d1.items()
print("item method to print all elements inside dictionary:",s2)

# dictionary methods pop(), items(), 
# and the in operator, which are routinely used when processing and validating structured data.

# Exercise 3: Dictionary from Two Lists

key=["name","age","rollno"]
value=["Vasundhara",33,1]

print("key value in dictionary from 2 list:",dict(zip(key,value)))# this will create a key value in
# dictrionary from 2 list

# Exercise 4: Clear Dictionary
d1={
    "Fname":"Vasundhara",
    "Lname": "Chaturvedi",
    "Age":33
}
print("Before clear dictionary",d1)
d1.clear()
print("After clear dictionary",d1)

# Exercise 5: Merge Dictionaries
d1={
    "Fname":"Vasundhara",
    "Lname": "Chaturvedi",
    "Age":33
}
d2={
    "Fruit1":"Apple",
    "School": "xyz",
    "Age1":33
}
d3={**d1,**d2}#concatenation here
print("concatenation of 2 dictionary",d3)


# Exercise 6: Access Nested Dictionary
person = {"name": "Carol", 
          "address":  {"city": "Paris","zip": "75001"}
           }

print("Value of zip",person["address"]["zip"])

# Exercise 7: Access ‘history’ Key From a Nested Dictionary

student = {"name": "Dave", 
           "grades": {"math": 88, "science": 92, "history": 75}
           }
print("History marks",student["grades"]["history"])

# Exercise 8: Initialize Dictionary with Default Values

# Given Input: keys = ["math", "science", "english", "history"] and default = 0

# Expected Output: {'math': 0, 'science': 0, 'english': 0, 'history': 0}

keys = ["math", "science", "english", "history"]
default=0
keys1=dict.fromkeys(keys,default)
print("Dictionary with Default Values",keys1)

# Exercise 9: Rename a Key of Dictionary Renaming Key(Lname)to (Rollno)
d1={
    "Fname":"Vasundhara",
    "Lname": "Chaturvedi",
    "Age":33
}
d1["rollno"]= d1.pop("Lname")#Renaming Key(Lname)to (Rollno)
print(d1)

# Exercise 10: Delete a List of Keys
d1={
    "Fname":"Vasundhara",
    "Lname": "Chaturvedi",
    "Age":33
}
d2=["Fname","Age",]

for i in d2:
    d1.pop(i,None)

print(d1)

