# Program 6: Circle Calculations
print("="*50)
print("Program 6: Circle Calculations")
print("="*50)

import math

radius = float(input("Enter radius of circle: "))
diameter = 2 * radius
circumference = 2 * math.pi * radius
area = math.pi * radius ** 2

print(f"Radius: {radius}")
print(f"Diameter: {diameter:.2f}")
print(f"Circumference: {circumference:.2f}")
print(f"Area: {area:.2f}")

print("\n")