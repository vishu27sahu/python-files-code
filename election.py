
# age=int(input("Enter your age"))
# if age>=21:
#     print("you are eligble for election")
# else:
#     print("you are not eligible for election")

age=int(input("Enter age: "))
if age>=21:
    print("you are eleigible for vote")
elif age>=18 and age<21:
    print("you are eligible for voting  but not particpate")
else:
    print("you are not eleigible to vote and particpate")