# Fluid Property

def menu():
    print("\n----Fluid Analyzer----")
    print(" ")
    print("1. Reynolds Number")
    print("2. Pressure Drop")
    print("3. Flow Rate")
    print("4. Exit")
    print(" ")

def reynolds():
    velocity = float(input("Enter velocity (m/s): "))
    diameter = float(input("Enter diameter (m): "))
    density = float(input("Enter density (kg/m^3): "))
    viscosity = float(input("Enter viscosity (Pa*s): "))

    result = (density * velocity * diameter) / viscosity

    print("Reynolds Number: ", result)


def pressure_drop():
    friction = float(input("Enter friction factor: "))
    length = float(input("Enter pipe length (m) : "))
    diameter = float(input("Enter pipe diameter (m): "))
    density = float(input("Enter density: "))
    velocity = float(input("Enter velocity: "))

    pressure = friction * (length / diameter) * ((density * velocity ** 2) / 2)

    print("Pressure Drop: ", pressure)


def flow_rate():
    diameter = float(input("Enter pipe diameter (m): "))
    velocity = float(input("Enter velocity (m/s): "))

    area = 3.14159 * (diameter / 2) ** 2
    flow = area * velocity

    print("Flow Rate: ", flow)


while True:
    menu()

    choice = input("Select option: ")

    if choice == "1":
        reynolds()

    elif choice == "2":
        pressure_drop()

    elif choice == "3":
        flow_rate()

    elif choice == "4":
        break

    else:
        print("Invalid Choice!")
