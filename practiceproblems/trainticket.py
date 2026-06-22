#train ticket fare calculator
base_fare = float(input("enter base fare:"))
age = int(input("enter age:"))
ac_coach = input("ac coach (yes/no):")
festival = input("festival season (yes/no):")
fare = base_fare
if age < 12:
    fare = base_fare * 0.50
elif age >= 60:
    fare = base_fare * 0.60
else:
    fare = base_fare
if ac_coach.lower() == "yes":
    fare = fare +(fare * 0.30)
if festival.lower() == "yes":
    fare = fare + (fare * 0.10)
print("final ticket fare =", fare)
    





               
