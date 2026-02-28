# Program 15: Area of Equilateral Triangle
print("="*50)
print("Program 15: Equilateral Triangle Area")
print("="*50)

import math

side = float(input("Enter side length of equilateral triangle: "))
area = (math.sqrt(3) / 4) * side ** 2
print(f"Area of equilateral triangle = {area:.2f}")

print("\n")