# ASSIGNMENT 5
# Electronic Configuration and Periodic Properties Calculator

# Database of first 20 elements
elements = {
    1: ("Hydrogen", "H"),
    2: ("Helium", "He"),
    3: ("Lithium", "Li"),
    4: ("Beryllium", "Be"),
    5: ("Boron", "B"),
    6: ("Carbon", "C"),
    7: ("Nitrogen", "N"),
    8: ("Oxygen", "O"),
    9: ("Fluorine", "F"),
    10: ("Neon", "Ne"),
    11: ("Sodium", "Na"),
    12: ("Magnesium", "Mg"),
    13: ("Aluminium", "Al"),
    14: ("Silicon", "Si"),
    15: ("Phosphorus", "P"),
    16: ("Sulfur", "S"),
    17: ("Chlorine", "Cl"),
    18: ("Argon", "Ar"),
    19: ("Potassium", "K"),
    20: ("Calcium", "Ca")
}

# Aufbau principle: orbital filling order
orbitals = [
    ("1s", 2),
    ("2s", 2),
    ("2p", 6),
    ("3s", 2),
    ("3p", 6),
    ("4s", 2),
    ("3d", 10),
    ("4p", 6),
    ("5s", 2),
    ("4d", 10),
    ("5p", 6),
    ("6s", 2),
    ("4f", 14),
    ("5d", 10),
    ("6p", 6),
    ("7s", 2)
]


# Function to calculate electronic configuration
def electronic_configuration(z):

    remaining = z
    config = []

    for orbital, capacity in orbitals:

        if remaining == 0:
            break

        electrons = min(remaining, capacity)

        config.append((orbital, electrons))

        remaining -= electrons

    return config


# Function to display element properties
def display_properties(z):

    if z not in elements:
        print("Invalid atomic number! Enter 1 to 20.")
        return

    name, symbol = elements[z]

    config = electronic_configuration(z)

    # Electronic configuration display
    configuration = " ".join(
        orbital + str(electrons)
        for orbital, electrons in config
    )

    # Find period
    period = max(int(orbital[0]) for orbital, e in config)

    # Find block
    block = config[-1][0][-1]

    # Calculate valence electrons
    valence = sum(
        electrons
        for orbital, electrons in config
        if int(orbital[0]) == period
    )

    # Element classification
    if block == "d":
        category = "Transition Element"
    elif block == "f":
        category = "Inner Transition Element"
    else:
        category = "Representative Element"

    # Display output
    print("\n========== ELEMENT DETAILS ==========")

    print("Atomic Number:", z)
    print("Element Name:", name)
    print("Symbol:", symbol)

    print("Electronic Configuration:", configuration)

    print("Period:", period)
    print("Block:", block.upper())
    print("Valence Electrons:", valence)
    print("Classification:", category)

    print("=====================================")


# Function to display first 20 elements
def display_database():

    print("\n========== FIRST 20 ELEMENTS ==========")

    for z in elements:

        name, symbol = elements[z]

        config = electronic_configuration(z)

        configuration = " ".join(
            orbital + str(electrons)
            for orbital, electrons in config
        )

        period = max(int(orbital[0]) for orbital, e in config)

        valence = sum(
            electrons
            for orbital, electrons in config
            if int(orbital[0]) == period
        )

        print("\nAtomic Number:", z)
        print("Name:", name)
        print("Symbol:", symbol)
        print("Electronic Configuration:", configuration)
        print("Valence Electrons:", valence)

    print("\n========================================")


# Main program
while True:

    print("\n======================================")
    print(" ELECTRONIC CONFIGURATION CALCULATOR")
    print("======================================")

    print("1. Calculate Element Properties")
    print("2. Display First 20 Elements Database")
    print("3. Exit")

    choice = input("\nEnter your choice: ")

    if choice == "1":

        try:
            z = int(input("Enter Atomic Number (1-20): "))
            display_properties(z)

        except ValueError:
            print("Please enter a valid integer!")

    elif choice == "2":

        display_database()

    elif choice == "3":

        print("Thank you for using the calculator!")
        break

    else:

        print("Invalid choice! Please try again.")