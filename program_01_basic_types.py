# Program 18: Compound Interest
print("="*50)
print("Program 18: Compound Interest")
print("="*50)

principal = float(input("Enter Principal amount (P): "))
rate = float(input("Enter Rate of interest (R) per annum: "))
time = float(input("Enter Time period (T) in years: "))
n = int(input("Enter number of times interest compounded per year: "))

# Compound Interest formula: A = P(1 + r/n)^(nt)
rate_decimal = rate / 100
amount = principal * (1 + rate_decimal/n) ** (n * time)
compound_interest = amount - principal

print(f"\nPrincipal: ${principal:.2f}")
print(f"Rate: {rate}% per annum")
print(f"Time: {time} years")
print(f"Compounded: {n} times per year")
print(f"Compound Interest: ${compound_interest:.2f}")
print(f"Total Amount: ${amount:.2f}")

print("\n")
print("="*50)
print("All programs completed successfully!")
print("="*50)