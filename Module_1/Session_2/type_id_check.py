#Ques-4:
#type_id_check.py

fee = 1500
rate = 5.5
gym_name = "BigBoss Fitness Gym"
is_open = True
workouts = ["Cardio", "Strength Training", "Yoga"]
trainer ={
    "name": "Karunakar",
    "age": 24,
}  

print("Fee:", type(fee))
print("Rate:", type(rate))
print("Gym Name:", type(gym_name))
print("Is Open:", type(is_open))
print("Workouts:", type(workouts))
print("Trainer:", type(trainer))

fee_copy = fee
print("Fee Copy:", type(fee_copy))
print("Fee ID:", id(fee))
print("Fee Copy ID:", id(fee_copy))

#After giving new value to fee variable
fee = 2000
print("Fee Id:", id(fee))
print("Fee Copy Id:", id(fee_copy))
