#if-else, match-case

# age = 19
# if age>=18:
#     print("Eligible for voting")
# else:
#     print("Not eligible for voting")

a = 10000
b = 5000
c = 2000

# if a>b:
#     if a>c:
#         print("A is greater")
#     else:
#         print("C is greater ")
# else:
#     if b>c:
#         print("B is greater")   
#     else:
#         print("C is greater")   


# if a>b and a>c:
#     print("A is greater ")
# elif b>c and b>a:
#     print("B is greater ")
# elif c>a and c>b:
#     print("C is greater ")  
# else:
#     print("Something went wrong")


#match-case
choice = 4
match choice:
    case 1: print("English")
    case 2: print("Hindi")
    case 3: print("Science")
    case _: print("Invalid choice")