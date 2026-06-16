class Animal:
    def speak(self):
        print("Animal speaks")

class Dog(Animal):
    def speak(self):
        print("Dog barks")
dog=Dog()
dog.speak()

# Single and multilevel Inheritance
class A:
    a=10
class B(A):
    b=20
class C(B):
    c=30
obj=C()
print(obj.a)
print(obj.b)
print(obj.c)

#  Hierarchialinheritence
class A1: 
    a=100
class B1:
    b=200
class C1(A1,B1):
    c=300   
obj=C1()
print(obj.a)
print(obj.b)
print(obj.c)

# if we want to create B1 object and trying to call A and C attributes it will not print cz B does not have A and C data
obj=B1()
# print(obj.a)
print(obj.b)
# print(obj.c)

#multiple inheritance
class A1: 
    a=1
class B1(A1):
    b=2
class C1(A1):
    c=3

# obj4=A1()
# print( "multiple",obj4.a)
# print(obj4.b)
# print(obj4.c)

obj5=B1()
print(obj5.a)
print(obj5.b)

obj5=C1()
print(obj5.a)
# print(obj5.b)
print(obj5.c)


# hybrid inherience
class A1: 
    a=50
class B1(A1):
    b=51
class C1(A1):
    c=52
class D1(B1,C1):
    d=53

ob=D1()
print(ob.b)
print(ob.c)
print(ob.a)
print(ob.d)