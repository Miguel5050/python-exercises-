# main.py - Master Program to Run All Exercises
import os
import sys

def clear_screen():
    """Clear the terminal screen"""
    os.system('cls' if os.name == 'nt' else 'clear')

def show_menu():
    """Display the main menu"""
    print("="*60)
    print("PYTHON BASIC EXERCISES".center(60))
    print("="*60)
    print("\n1.  Basic Data Types")
    print("2.  Sum of Two Numbers")
    print("3.  All Arithmetic Operations")
    print("4.  Rectangle Perimeter")
    print("5.  Rectangle Area")
    print("6.  Circle Calculations")
    print("7.  Length Conversion (cm to m/km)")
    print("8.  Celsius to Fahrenheit")
    print("9.  Fahrenheit to Celsius")
    print("10. Days to Years/Weeks/Days")
    print("11. Power of Number (x^y)")
    print("12. Square Root")
    print("13. Third Angle of Triangle")
    print("14. Triangle Area (Base & Height)")
    print("15. Equilateral Triangle Area")
    print("16. Marks Calculation")
    print("17. Simple Interest")
    print("18. Compound Interest")
    print("\n0.  Exit")
    print("="*60)

def run_program(program_num):
    """Run the selected program"""
    programs = {
        1: "program_01_basic_types.py",
        2: "program_02_sum.py",
        3: "program_03_arithmetic.py",
        4: "program_04_rectangle_perimeter.py",
        5: "program_05_rectangle_area.py",
        6: "program_06_circle.py",
        7: "program_07_length_conversion.py",
        8: "program_08_celsius_to_fahrenheit.py",
        9: "program_09_fahrenheit_to_celsius.py",
        10: "program_10_days_conversion.py",
        11: "program_11_power.py",
        12: "program_12_square_root.py",
        13: "program_13_triangle_angle.py",
        14: "program_14_triangle_area.py",
        15: "program_15_equilateral_triangle.py",
        16: "program_16_marks.py",
        17: "program_17_simple_interest.py",
        18: "program_18_compound_interest.py"
    }
    
    if program_num in programs:
        filename = programs[program_num]
        if os.path.exists(filename):
            print(f"\nRunning Program {program_num}...")
            print("-"*40)
            os.system(f'python "{filename}"')
        else:
            print(f"\nError: {filename} not found!")
    else:
        print("\nInvalid program number!")

def main():
    """Main program loop"""
    while True:
        clear_screen()
        show_menu()
        
        try:
            choice = int(input("\nEnter your choice (0-18): "))
            
            if choice == 0:
                print("\nThank you for using Python Exercises!")
                print("Goodbye!")
                break
            elif 1 <= choice <= 18:
                run_program(choice)
                input("\nPress Enter to continue...")
            else:
                print("\nInvalid choice! Please enter 0-18.")
                input("Press Enter to continue...")
        except ValueError:
            print("\nInvalid input! Please enter a number.")
            input("Press Enter to continue...")

if __name__ == "__main__":
    main()