#water bottle tracker
#input
N = int(input("enter number of hours"))
glasses = list(map(int, input("enter glasses count:").split()))
water_intake = 0
hours = 0

for i in glasses:
    water_intake += i
    hours += 1
    if water_intake >= 8:
        break
print("hours:", hours)
print("water intake:", water_intake)