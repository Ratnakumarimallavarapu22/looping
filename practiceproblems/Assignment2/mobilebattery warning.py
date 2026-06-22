#mobile battery warning system
#input
battery = int(input("enter battery percentage:"))
usage = int(input("enter  battery usage per hour:")) 

hours = 0
while battery > 20:
    battery = battery - usage
    hours += 1

#output
print("hours:",hours)
print("battery left:", battery)