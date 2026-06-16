# For Loop

# Syntax:
for i in range(5): 
  print("Uncodemy")

for i in range(1,11):
  print(i)

# for i in collections: unable to understand
#   print(i)

for i in range(11): 
  print(i, end=" ")
  print(end="\n")


# # 1.Print first 10 natural numbers using for loop

for i in range(1,10):
  print(i)

# # Exercise 2: Calculate sum of all numbers from 1 to a given number

sum=0
for i in range(1,5):
    sum=sum+i
print(sum)

# n= int(input("enter a number: "))
# sum=0
# for i in range(1, n+1):
#     sum+=sum+i
# print(sum)
  

# # Exercise 3: Print multiplication table of a given number

n= int(input("enter a number: "))
mul=1
for i in range(1, 11):
    mul=i*n
    print(n,"x",i,"=",mul)


# # Exercise 4: Count the total number of digits in a number doubt

n= int(input("Enter a number"))
count=0
for i in str(n):
    count=count+1
print(count)



# # Exercise 5: Display numbers from -10 to -1 using for loop

for i in range(-11,0):
    print(i, end=" ")


# # Exercise 6: Display a message “Done” after the successful execution of the for loop

for i in range(5):
   print(i)

print(end="\n" "Done")

print("Done")
