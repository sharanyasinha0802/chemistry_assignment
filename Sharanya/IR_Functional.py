# Assignment 8: IR Functional Group Identification
# Engineering Chemistry

# Database of IR absorption frequencies
functional_groups = {
    "C=O": (1700, 1700),
    "O-H": (3200, 3600),
    "C-H": (2850, 3000)
}

print("======================================")
print(" IR FUNCTIONAL GROUP IDENTIFICATION")
print("======================================")

# Function to identify functional group
def identify_group(wavenumber):

    found = False

    for group, limits in functional_groups.items():

        lower, upper = limits

        if lower <= wavenumber <= upper:
            print("Probable Functional Group:", group)
            found = True

    if not found:
        print("No matching functional group found.")


# Main program
while True:

    print("\n1. Identify Functional Group")
    print("2. Identify Multiple IR Peaks")
    print("3. Exit")

    choice = input("\nEnter your choice: ")

    if choice == "1":

        try:
            peak = float(input("Enter IR peak value (cm^-1): "))

            if peak <= 0:
                print("Please enter a positive value.")
            else:
                identify_group(peak)

        except ValueError:
            print("Please enter a valid number.")

    elif choice == "2":

        try:
            n = int(input("Enter number of IR peaks: "))

            if n <= 0:
                print("Enter a positive number of peaks.")
                continue

            peaks = []

            for i in range(n):
                value = float(input(
                    "Enter peak " + str(i + 1) + " (cm^-1): "
                ))

                peaks.append(value)

            print("\n========== RESULTS ==========")

            for peak in peaks:
                print("\nIR Peak:", peak, "cm^-1")
                identify_group(peak)

        except ValueError:
            print("Please enter valid numerical values.")

    elif choice == "3":

        print("Thank you for using the program!")
        break

    else:
        print("Invalid choice! Please try again.")