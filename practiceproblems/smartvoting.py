#smart voting eligibility system
age = int(input("enter your age:"))
citizen = input("are you a citizen? (yes/no):")
voter_id = input("do you have a voter id?(yes/no):")
if age >= 18 and citizen.lower() == "yes" and voter_id.lower() == "yes":
    print("eligible to vote")
    if age > 60:
        print("priority voting allowed")
else:
    print("not eligible to vote")