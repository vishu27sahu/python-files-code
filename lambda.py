a=lambda x,y,z:x+y+z
print(a(1,2,3))

b=lambda x: x*x
print(b(2))

c=lambda x,y: x-y
print(c(5,6))

d=lambda x,y: x/y
print(d(4,6))

e=lambda x,y: x**y
print(e(4,6))

# Write a Python program to sort tuples using Lambda.
a=(2,4,0,9,1)
b=list(a)
c=sorted(b,key=lambda x:x)
print("sorted",c)

# Write a Python program to square and cube every number in a given list of integers using Lambda
numbers=[1,2,3,4]

square=list(map(lambda x:x*x,numbers))
print("square of number",square)

cube=list(map(lambda x:x*x*x,numbers))
print("cube of number",cube)

# Write a Python program to count the even and odd numbers in a given list of integers using Lambda.
numbers=[1,2,3,4,5,6,7,8]

even=list(filter(lambda x:x%2==0,numbers))
print("even number",even)
count=0
for i in even:
    count+=1
print("count of even number",count)



# Write a Python program to add two given lists using map and lambda.
a1=[1,2,3,4]
a2=[5,6,7,8]
add=list(map(lambda x,y:x+y,a1,a2))
print("Addition of 2 list",add)

#tuple to list
T=(1,2,3)
print(list(T))

#set to list
S={5,4,6}
print(list(S))

#Dictionary(items) to list
d={"a":1}
print(tuple(d))
print(tuple(d.items()))

# convert list with dupicates to set 
L=[1,2,2,3,3]
print(set(L))

# Tuples to set
t=(5,4,4,6)
print(set(t))

#Converting to Dictiomary
# A list of tuple(pairs)

pairs=[("name","Alice"),("age",25)]
d=dict(pairs)
print(d)
print(dict(pairs))

# Two list into dictionary
Keys=["id","role","salary"]
values=[101,"Admin",5000]

d=dict(zip(Keys,values))
print(d)

print(tuple(Keys)) #if i wamt to convert list to tuples



