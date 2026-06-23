#problem statement:

#take3 sides from user and check
#wheather triangle is
#1.ISOSCELES -->two sides are equal
#2.equilateral -->all sides are equal
#3.scalene -->three sides are different
side1 = float(input("Enter the length of the first side: "))
side2 = float(input("Enter the length of the second side: "))
side3 = float(input("Enter the length of the third side:"))
if side1 == side2 == side3:
    print("the triangle is equileteral")
elif side1 == side2 or side2 == side3 or side1 == side3:
    print("the triangle is isoscles")
else:
    print("the triangle is scalene")