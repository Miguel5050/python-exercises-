# Program 17: Simple Interest
print("="*50)
print("Program 17: Simple Interest")
print("="*50)

principal = float(input("Enter Principal amount (P): "))
rate = float(input("Enter Rate of interest (R) per annum: "))
time = float(input("Enter Time period (T) in years: "))

simple_interest = (principal * rate * time) / 100
total_amount = principal + simple_interest

print(f"\nPrincipal: ${principal:.2f}")
print(f"Rate: {rate}% per annum")
print(f"Time: {time} years")
print(f"Simple Interest: ${simple_interest:.2f}")
print(f"Total Amount: ${total_amount:.2f}")

print("\n")