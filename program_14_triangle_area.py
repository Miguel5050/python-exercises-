# Program 13: Find Third Angle of Triangle
print("="*50)
print("Program 13: Third Angle of Triangle")
print("="*50)

angle1 = float(input("Enter first angle: "))
angle2 = float(input("Enter second angle: "))

if angle1 + angle2 < 180:
    angle3 = 180 - (angle1 + angle2)
    print(f"Third angle = {angle3} degrees")
else:
    print("Invalid angles! Sum of two angles must be less than 180")

print("\n")