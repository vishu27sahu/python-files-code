a=1
while(a<=8):
    print("vasundhara")
    a+=1

# Exercise 1: Print first 10 natural numbers using while loop

a=1
while (a<11):
    print(a)
    a+=1


# Exercise 2: Calculate sum of all numbers from 1 to a given number
i=1
sum=0
n=int(input("Enter a number"))

while(i<=n):
    sum+=i
    i+=1
print(sum)

# Exercise 3: Print multiplication table of a given number

i=1
mul=1
n=int(input("Enter a number"))

while(i<=n):
    mul=n*i
    print(n,"*",i,"=",mul)
    i+=1

   



# Exercise 4: Display numbers from a string using a loop

a="vasundhara"
i=0
#1234567890
while i<len(a):
    print(a[i],end=" ")

    i+=1
print(end="\n")
a=str(input("Enter a string"))
i=0
while i<len(a):
        print(a[i],end=" ")
        i+=1
print(end="\n")


# Exercise 5: Count the total number of digits in a number

n=int(input("Enter a number"))
count=0
while i!=0:
    count+=1
    n//10
print(count)

a=int(input("Enter a number"))
count=0
#  012345
while a!=0:
     a=a//10 
     count+=1
   
    # 12345//10 1234.5
    # 1234//10 123.4
    # 123//10 12.3
    # 12/10 1.2

print(count)
