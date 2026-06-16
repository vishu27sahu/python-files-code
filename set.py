s1={24,25,25,"hello","hello",26,27.5,12}#it doesnt have index value so thats y its print in unordered way but print in unique elements
print(s1)
s1.add("vishu")
print(s1)
s1.remove(27.5)#there is 1 discard method which also remove the values
#  the difference between remove() and discard() is essential because one raises an error on missing elements while the other does not,
# making each suited to different real-world scenarios.
print(s1)

# Exercise 1: Basic Set Operations
s1={9,1,1,"hello","hello",26,27.5,12,12}
print(s1)
s1.add("vasundhara")
print(s1)
s1.remove(27.5)
print(s1)
s1.discard(12)
print(s1)


# Exercise 2: Clear All Elements
s1={0,1,1,"pihu","hello",20,27.5,11,11}
s1.clear()
print(s1)

# Exercise 3: Find the Length of a Set
s1={0,1,1,"pihu","hello",20,27.5}
print(" Length :",len(s1)) # print lenght but it will count only unique elements

# Exercise 4: Check if a Set is Empty
s1={0,1,1,"pihu","hello",20,27.5}

if len(s1)==0:  # Check if the list is empty
    print("set is empty")
else:
    print("set is not empty")

# Exercise 5: Union of Sets
s1={0,1,1,"pihu","hello",20,27.5}
s2={10,20,20,"Vasu","hello",24,27}
union_set=s1|s2 #this will  combine values  but print unique
print("union_set",union_set)

# Exercise 6: Intersection of Sets it will print common value

s1={0,1,1,"pihu","hello",20,27.5}
s2={10,20,20,"Vasu","hello",24,27}
intersection_set=s1&s2 #print common values
print("intersection_set values",intersection_set)

# Exercise 7: Difference of Sets
#  it will remove the elements from s2 which is not present in s1 and also the common value
s1={0,1,1,"pihu","hello",20,27.5} 
s2={10,20,20,"Vasu","hello",24,27}
difference_set= s1-s2
print("Difference set values",difference_set)


# Exercise 8: Symmetric Difference 
#it will remove the common value from both the set which is hello and 20 here and print in comibne set also
#  as the set will remove the common value print the result
s1={0,1,1,"pihu","hello",20,27.5}
s2={10,20,20,"Vasu","hello",24,27}
s3=s1.symmetric_difference(s2)
print("symmetric_difference",s3)


# Exercise 9: Find Max and Min
s1={0,1,1,20,27.5}
print(min(s1))
print(max(s1))

# Exercise 10: Sum of Set Elements
s1={0,1,1,20,27.5}
print("sum",sum(s1))

# Exercise 11: Add a List of Elements
s1={0,1,1,20,27.5}
s2=[10,20, 30, 1]
s1.update(s2)#update is adding multiple elemnts (ex-list)but add method only add only 1 element
print("Add a List of Elements",s1)


s7={1,2,3,4,5,"Vasundhara",True}
s8={0,9,8,7,6,5,4}
s9=s7.symmetric_difference(s8)
print("symmetric_difference",s9)