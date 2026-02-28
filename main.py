# Program 1: Basic Data Types Input/Output
print("="*50)
print("Program 1: Basic Data Types")
print("="*50)

# Integer
int_num = int(input("Enter an integer: "))
print(f"Integer: {int_num}, Type: {type(int_num)}")

# Float
float_num = float(input("Enter a float number: "))
print(f"Float: {float_num}, Type: {type(float_num)}")

# String
string_val = input("Enter a string: ")
print(f"String: {string_val}, Type: {type(string_val)}")

# Boolean (comparing input)
bool_val = input("Enter 'True' or 'False': ").lower() == 'true'
print(f"Boolean: {bool_val}, Type: {type(bool_val)}")

print("\n")