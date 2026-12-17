# Assignment 7: Beer-Lambert Law Calculator
# Engineering Chemistry

print("======================================")
print(" BEER-LAMBERT LAW CALCULATOR")
print("======================================")

# Formula: A = epsilon * c * l

try:
    # Taking input from user
    absorbance = float(input("Enter absorbance (A): "))

    molar_absorptivity = float(
        input("Enter molar absorptivity (epsilon): ")
    )

    path_length = float(
        input("Enter path length (l) in cm: ")
    )

    # Checking valid values
    if molar_absorptivity <= 0 or path_length <= 0:
        print("Error: Molar absorptivity and path length must be positive.")

    else:
        # Calculating concentration
        concentration = absorbance / (molar_absorptivity * path_length)

        # Displaying results
        print("\n========== RESULTS ==========")

        print("Absorbance =", absorbance)

        print("Molar Absorptivity =", molar_absorptivity)

        print("Path Length =", path_length, "cm")

        print("Concentration =", concentration, "mol/L")

        print("==============================")

except ValueError:
    print("Error: Please enter valid numerical values.")