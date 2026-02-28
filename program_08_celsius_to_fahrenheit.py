# Program 12: Square Root of Number
print("="*50)
print("Program 12: Square Root")
print("="*50)

import math

num = float(input("Enter a number: "))
if num >= 0:
    sqrt = math.sqrt(num)
    print(f"Square root of {num} = {sqrt}")
else:
    print("Cannot calculate square root of negative number")

print("\n")