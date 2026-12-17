
# BT-101 ENGINEERING CHEMISTRY
# ASSIGNMENT 3
# LUBRICANT PROPERTY CALCULATOR

import math

print("PROGRAM STARTED SUCCESSFULLY!")
print("LUBRICANT PROPERTY CALCULATOR")


def get_number(message, positive=False):
    while True:
        try:
            value = float(input(message))

            if positive and value <= 0:
                print("Enter a value greater than zero.")
                continue

            return value

        except ValueError:
            print("Invalid input. Please enter a number.")


# Calculate Viscosity Index
def calculate_vi(v40, v100):

    if v100 < 2:
        print("VI cannot be calculated below 2 cSt.")
        return None

    if v100 > 70:
        L = 0.8353 * v100**2 + 14.67 * v100 - 216
        H = 0.1684 * v100**2 + 11.85 * v100 - 97

    else:
        print("Enter L and H from ASTM D2270 table.")
        L = get_number("Enter L value: ", True)
        H = get_number("Enter H value: ", True)

    if L <= H:
        print("Invalid L and H values.")
        return None

    if v40 <= H:
        vi = ((L - v40) / (L - H)) * 100

    else:
        N = (math.log10(H) - math.log10(v40)) / math.log10(v100)
        vi = ((10**N - 1) / 0.00715) + 100

    return round(vi, 2)


# Input lubricant details
def input_lubricant(number):

    print("\n========== LUBRICANT", number, "==========")

    name = input("Enter lubricant name: ")

    v40 = get_number("Viscosity at 40 C (cSt): ", True)
    v100 = get_number("Viscosity at 100 C (cSt): ", True)

    ratio = v40 / v100

    vi = calculate_vi(v40, v100)

    flash = get_number("Flash point (C): ")
    fire = get_number("Fire point (C): ")

    cloud = get_number("Cloud point (C): ")
    pour = get_number("Pour point (C): ")

    return {
        "name": name,
        "v40": v40,
        "v100": v100,
        "ratio": ratio,
        "vi": vi,
        "flash": flash,
        "fire": fire,
        "cloud": cloud,
        "pour": pour
    }


# Display results
def display_result(oil):

    print("\n========== RESULTS ==========")

    print("Lubricant:", oil["name"])
    print("Viscosity at 40 C:", oil["v40"], "cSt")
    print("Viscosity at 100 C:", oil["v100"], "cSt")
    print("Viscosity Ratio:", round(oil["ratio"], 2))

    if oil["vi"] is not None:
        print("Viscosity Index:", oil["vi"])
    else:
        print("Viscosity Index: Not available")

    print("Flash Point:", oil["flash"], "C")
    print("Fire Point:", oil["fire"], "C")

    if oil["fire"] > oil["flash"]:
        print("Fire point is higher than flash point.")
    else:
        print("Fire point is not higher than flash point.")

    print("Cloud Point:", oil["cloud"], "C")
    print("Pour Point:", oil["pour"], "C")


# Main program
def main():

    oil1 = input_lubricant(1)
    oil2 = input_lubricant(2)

    print("\n========== LUBRICANT 1 ==========")
    display_result(oil1)

    print("\n========== LUBRICANT 2 ==========")
    display_result(oil2)

    print("\n========== COMPARISON ==========")

    if oil1["vi"] is not None and oil2["vi"] is not None:

        if oil1["vi"] > oil2["vi"]:
            print(oil1["name"], "has a higher Viscosity Index.")

        elif oil2["vi"] > oil1["vi"]:
            print(oil2["name"], "has a higher Viscosity Index.")

        else:
            print("Both lubricants have equal Viscosity Index.")

    else:
        print("VI comparison is not possible.")

    print("\nPROGRAM COMPLETED SUCCESSFULLY!")


if __name__ == "__main__":
    main()

