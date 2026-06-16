# Exercise 1: Basic Tuple Operations

a=(24,12.5,"Vasundhara",True,27)
    #       0123456789
#   0  1     2             3   4

print(a[2])
print(" Length :",len(a)) 
print(a[2:4])
print(a[1])
print(a)
print(a[::-1])# temperory reverse

# Exercise 2: The Trailing Comma
a=(5)#print only int value
b=(5,)#tuple with 1 elemnt print tuple value
print(type(a))
print(type(b))

# Exercise 3: Tuple Repetition
a=(1,2,"Vasu",27)
print(a*4)

# Exercise 4: Tuple Concatenation
a=(1,2,"Vasu",27)
b=(24,25,"hello",26)
print(a+b)

# Exercise 5: Tuple Slicing
a=(1,2,"Vasu",27)
print(a[1:3])

# Exercise 6: Tuple Reversal
a=(1,2,"Vasu",27)
print(a[::-1])# temperory reverse

# Exercise 7: Counting
a= (1,2,2,"Vasu",27,27,27,27)
b=a.count(27)
print(b)

# Exercise 8: Tuple Unpacking
a=(1,2,"Vasu",27)
b,c,d,e=a
print(b,c,d,e)

# Exercise 9: The Swap Trick
x=(10,20,"Vasu",30)
y=(40,"hello","Vishu",50)
y,x=x,y
print(y,x)


# Exercise 10: Nested Tuple Access
a=((1, 2, 3), (4, 5, 6), (7, 8, 9))
#   0               1       2
#   0  1  2    0  1  2    0  1  2    
print(a[0])
print(a[1][1])

print(a[2][1])
print(a[1][2])
