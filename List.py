a=[12,12.5,"Vasundhara",True,12]
#           0123456789
#   0  1     2             3   4


print(a[1])
print(a[2][3])
print(a[1:4])
a.reverse()#permanently reverse 
print(a[1])
print(a)
print(a[::-1])# temperory reverse

# Exercise 1. Perform Basic List Operations
a=[12,12.5,"Vasundhara",True,12]
    #       0123456789
#   0  1     2             3   4

print(a[2])# Access the third element of a list
print("List Length :",len(a)) #List Length: Print the total number of items
if len(a)==0:  # Check if the list is empty
    print("list is empty")
else:
    print("List is not empty")


# Exercise 2. Perform List Manipulation
# Change Element: Change the second element of a list to 200 and print the updated list.
a[2]=100
print(a)

# Append Element: Add 600 to the end of a list and print the new list.
a.append(600)
print("AFter appending 600:",a)

# Insert Element: Insert 300 at the third position (index 2) of a list and print the result.
a.insert(2,300)
print("After inserting 300 at index 2:",a)

# Remove Element (by value): Remove 600 from the list and print the list.
a.remove(600) 
print("After Removing 600:",a)

# Remove Element (by index): Remove the element at index 0 from the list print the list.
a.pop(0)
print("Remove element at index 0:",a)


#Exercise 3. Sum and Average of All Numbers in a List
a=[1,2,3,4,5]
# total=0
# for i in a:
#     total+=i
# print(total)
# print(len(a))

#another method to print sum
sum=sum(a)
print("Another method to print sum:",sum)
avg=sum/len(a)
print("Average :",avg)

# # Exercise 4. Find Maximum and Minimum from List
print("maximum number of list",max(a))
print("minimum number of list",min(a))

# Exercise 5. Calculate the Product of All Elements

a=[1,2,3,4,5]
mul=1
for i in a:
    mul=mul*i
    print(mul)# print multiply 1 by 1 inside a loop

print(mul)# print multiply complete array


# Exercise 6. Count Even and Odd Numbers
a=[1,2,34,56,3,9,5,7,10]

even=0
odd=0
for i in a:
    if i%2==0:
        even+=1
    else:
        odd+=1

print("Display count of even number:",even)
print("Display count of even number:",odd)     
     
# Exercise 7. Reverse a List
a=[24,25,27,1,"Vishu", "Chikky", "pihu"]
a.reverse()
print("Reverse the list:",a)

# Exercise 8. Sort a List of Numbers
a=[1, 5, 0, 2, 27, 25, 24]
a.sort()
print("Sorting the list", a)
# Exercise 9. Create a Copy of a List
a=[1, 5, 0, 2, 27, 25, 24]
b=a.copy()
print("value in list A", a)
print("copied value in list B", b)

#Excercise 10. Combine Two Lists 
a=[24,25,27,1,"Vishu", "Chikky", "pihu"] #we can use extend method as well for concatenation
b=[1, 5, 0, 2, 27, 25, 24]
print("Combine list",a+b)




