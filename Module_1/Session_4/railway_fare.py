#Q-1
# distance = float(input("Enter the distance in kilometers: "))
# travel_class = input("Enter the travel class (SL, 3A or 2A): ")

# if travel_class == "SL":
#     fare = distance * 0.80
#     print("Total fare for SL class: Rs.", fare)
# elif travel_class == "3A":
#     fare = distance * 2.10
#     print("Total fare for 3A class: Rs.", fare)
# elif travel_class == "2A":
#     fare = distance * 3.00
#     print("Total fare for 2A class: Rs.", fare)
# else:
#     print("Error: Invalid travel class!")
#     print("Please enter a valid travel class (SL, 3A or 2A).")



# Q-2
# distance = float(input("Enter the distance in kilometers: "))
# travel_class = input("Enter the travel class (SL, 3A or 2A): ")
# age = int(input("Enter the age of the passenger: "))

# if travel_class == "SL":
#     fare = distance * 0.80
#     if age >=60:
#         concession = fare * 40 / 100
#     elif age < 12:
#         concession = fare * 50 / 100
#     else:
#         concession = 0
#     final_fare = fare - concession
#     # print("Total fare for SL class: Rs.", final_fare)
# elif travel_class == "3A":
#     fare = distance * 2.10
#     print("Total fare for 3A class: Rs.", fare)
# elif travel_class == "2A":
#     fare = distance * 3.00
#     print("Total fare for 2A class: Rs.", fare)
# else:
#     print("Error: Invalid travel class!")
#     print("Please enter a valid travel class (SL, 3A or 2A).")

# # print fare details
# print("-----------------------------------")
# print("\n       Railway Fare Details        ")
# print("-----------------------------------")
# print("travel_class: ", travel_class)
# print("passenger age: ", age)
# print("fare: Rs.", fare)
# print("concession: Rs.", concession)
# print("final fare: Rs.", final_fare)
# print("-----------------------------------")


# Q-3
# distance = float(input("Enter the distance in kilometers: "))
# travel_class = input("Enter the travel class (SL, 3A or 2A): ")
# age = int(input("Enter the age of the passenger: "))

# if travel_class == "SL":
#     fare = distance * 0.80

#     if age >=60:
#         concession = fare * 40 / 100
#     elif age < 12:
#         concession = fare * 50 / 100
#     else:
#         concession = 0

# elif travel_class == "3A":
#     fare = distance * 2.10
#     concession = 0
#     # print("Total fare for 3A class: Rs.", fare)
# elif travel_class == "2A":
#     fare = distance * 3.00
#     concession = 0
#     # print("Total fare for 2A class: Rs.", fare)
# else:
#     print("Error: Invalid travel class!")
#     print("Please enter a valid travel class (SL, 3A or 2A).")

# final_fare = fare - concession

# # print fare details
# print("-----------------------------------")
# print("       Railway Fare Details        ")
# print("-----------------------------------")
# print("travel_class: ", travel_class)
# print("passenger age: ", age)
# print("distance: ", distance, "km")
# print("fare: Rs.", fare)
# print("concession: Rs.", concession)
# print("final fare: Rs.", final_fare)
# print("-----------------------------------")



# Q-4
from typing import final


distance = float(input("Enter the distance in kilometers: "))
travel_class = input("Enter the travel class (SL, 3A or 2A): ")
age = int(input("Enter the age of the passenger: "))

if distance <= 0:
    print("Error: Distance must be greater than zero!")

elif travel_class == "SL":
    fare = distance * 0.80

    if age >=60:
        concession = fare * 40 / 100
    elif age < 12:
        concession = fare * 50 / 100
    else:
        concession = 0

    final_fare = fare - concession  

elif travel_class == "3A":
    fare = distance * 2.10  
    concession = 0
    final_fare = fare

elif travel_class == "2A":
    fare = distance * 3.00  
    concession = 0
    final_fare = fare

else:
    print("Error: Invalid travel class!")
    print("Please enter a valid travel class (SL, 3A or 2A).")

if distance > 0 and travel_class in ["SL", "3A", "2A"]:
    # print fare details
    print("-----------------------------------")
    print("       Railway Fare Details        ")
    print("-----------------------------------")
    print("travel_class: ", travel_class)
    print("passenger age: ", age)
    print("distance: ", distance, "km")
    print("fare: Rs.", fare)
    print("concession: Rs.", concession)
    print("final fare: Rs.", final_fare)
    print("-----------------------------------")

# Output_1:
# Enter the distance in kilometers: 250
# Enter the travel class (SL, 3A or 2A): SL
# Enter the age of the passenger: 65
# -----------------------------------
#        Railway Fare Details        
# -----------------------------------
# travel_class:  SL
# passenger age:  65
# distance:  250.0 km
# fare: Rs. 200.0
# concession: Rs. 80.0
# final fare: Rs. 120.0
# -----------------------------------

# Output_2:
# Enter the distance in kilometers: 100
# Enter the travel class (SL, 3A or 2A): SL
# Enter the age of the passenger: 8
# -----------------------------------
#        Railway Fare Details        
# -----------------------------------
# travel_class:  SL
# passenger age:  8
# distance:  100.0 km
# fare: Rs. 80.0
# concession: Rs. 40.0
# final fare: Rs. 40.0
# -----------------------------------

# Output_3:
# Enter the distance in kilometers: 400
# Enter the travel class (SL, 3A or 2A): 3A
# Enter the age of the passenger: 35
# -----------------------------------
#        Railway Fare Details        
# -----------------------------------
# travel_class:  3A
# passenger age:  35
# distance:  400.0 km
# fare: Rs. 840.0
# concession: Rs. 0
# final fare: Rs. 840.0
# -----------------------------------

# Output_4:
# Enter the distance in kilometers: -50
# Enter the travel class (SL, 3A or 2A): 2A
# Enter the age of the passenger: 30
# Error: Distance must be greater than zero!

# Output_5:
# Enter the distance in kilometers: 200
# Enter the travel class (SL, 3A or 2A): AC
# Enter the age of the passenger: 40 
# Error: Invalid travel class!
# Please enter a valid travel class (SL, 3A or 2A).