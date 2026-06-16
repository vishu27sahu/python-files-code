list=[]
n=int(input("Enter a range of list"))


# def sum(l):
#     sum=0
#     for i in l:
#         sum+=i

#     print(sum)

for i in range(n):
        element= input("Enter a list elements") #if we need integer value only we can pass int value by default it will dynamacilly value will be string
        list.append(element)
print(list)
# sum(list)