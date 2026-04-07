import math

# Functions for each shape
def square():
    side = float(input("Enter side of square: "))
    return side * side

def rectangle():
    length = float(input("Enter length: "))
    breadth = float(input("Enter breadth: "))
    return length * breadth

def circle():
    radius = float(input("Enter radius: "))
    return math.pi * radius * radius

def triangle():
    base = float(input("Enter base: "))
    height = float(input("Enter height: "))
    return 0.5 * base * height

def parallelogram():
    base = float(input("Enter base: "))
    height = float(input("Enter height: "))
    return base * height


# Main program
while True:
    print("\n===== AREA CALCULATOR =====")
    print("1. Square")
    print("2. Rectangle")
    print("3. Circle")
    print("4. Triangle")
    print("5. Parallelogram")
    print("6. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        print("Area of Square =", square())

    elif choice == 2:
        print("Area of Rectangle =", rectangle())

    elif choice == 3:
        print("Area of Circle =", circle())

    elif choice == 4:
        print("Area of Triangle =", triangle())

    elif choice == 5:
        print("Area of Parallelogram =", parallelogram())

    elif choice == 6:
        print("Exiting program...")
        break

    else:
        print("Invalid choice! Try again.")