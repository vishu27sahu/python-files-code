def greet(name):
    print( "Hello," +name)
greet("Vasundhara")

def v1():
    print("Hello Uncodemy")
    
v1()

def b(num,a,b):
    print(num,a,b)
b("morning",1,2)

def add(a,b,c):
     return a+b+c
print(add(1,2,3))

# 1. Write a Python function to find the maximum of three numbers.
def max(a,b,c):
    if(a>b) and (a>c):
        print("Max is", a)
    elif b>c:
        print("Max is", b)
    else:
        print("Max is", c)

print(max(10,20,30))

# another method by using max
# def number(a,b,c):
#     print(max(number))
# number(10,20,30)


# x=int(input("Enter a number x"))
# y=int(input("Enter a number y"))
# z=int(input("Enter a number z"))

# max(x,y,z)


# 2. Write a Python function to sum all the numbers in a list.

# list=[]
# n=int(input("Enter a number"))


# def sum(l):
#     sum=0
#     for i in l:
#         sum+=i

#     print(sum)

#     for i in range(n):
#         element= int(input("Enter a number"))
#         list.append(element)
    
# sum(list)

a=[1,2,3,4,5]

# def sum(a):
#     sum=0
#     for i in a:
#         sum=sum+i
#         print("sum all the numbers in a list",sum)
#     print("sum of all the numbers in a list outside the loop",sum)
# sum(a)
#another method

def sum1(n):
 print("Adding value in list",sum(n))
sum1(a)


# 3. Write a Python function to multiply all the numbers in a list.
a=[1,2,3,4,5]

def mul(a1):
    mul=1
    for i in a1:
        mul=mul*i
        print("mul all the numbers in a list",mul)
    print("mul all the numbers in a list outside the loop",mul)
mul(a)



# 4. Write a Python function to calculate the factorial of a number (a non-negative integer).
#  The function accepts the number as an argument.

def fact(a):

    if(a>0):
            fact=1
            for i in range(1,a+1):
                fact=fact*i
            print("fact all the numbers ",fact)
    
# n=int(input("Enter a number"))
fact(5)

# 5. Write a Python program to print the even numbers from a given list.

def even(a):
    for i in a:
        if i%2==0:
            print(i)
    # else:
    #     print("its an odd number")
    

list=[10,20,1,5,8]   
# n=int(input("ENter a number"))
even(list)