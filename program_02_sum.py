# Program 16: Marks Calculation (Total, Average, Percentage)
print("="*50)
print("Program 16: Marks Calculation")
print("="*50)

subjects = []
marks = []
total_marks = 0

for i in range(1, 6):
    mark = float(input(f"Enter marks for subject {i} (out of 100): "))
    marks.append(mark)
    total_marks += mark

average = total_marks / 5
percentage = (total_marks / 500) * 100

print(f"\nTotal Marks: {total_marks}/500")
print(f"Average Marks: {average:.2f}")
print(f"Percentage: {percentage:.2f}%")

# Grade calculation
if percentage >= 90:
    grade = "A+"
elif percentage >= 80:
    grade = "A"
elif percentage >= 70:
    grade = "B"
elif percentage >= 60:
    grade = "C"
elif percentage >= 50:
    grade = "D"
else:
    grade = "F"

print(f"Grade: {grade}")

print("\n")