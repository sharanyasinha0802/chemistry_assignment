print("======================================")
print("      WATER QUALITY ANALYSIS")
print("======================================")

# Accept input values
sample_volume = float(input("Enter volume of water sample (mL): "))
edta_volume = float(input("Enter volume of EDTA consumed (mL): "))
molarity = float(input("Enter molarity of EDTA: "))

# Validate input
if sample_volume <= 0 or edta_volume < 0 or molarity < 0:
    print("Invalid input! Please enter valid values.")

else:
    # Calculate total hardness
    hardness = (edta_volume * molarity * 100000) / sample_volume

    print("\n---------- RESULTS ----------")
    print(f"Total Hardness: {hardness:.2f} mg/L as CaCO3")

    # Display water hardness category
    if hardness <= 60:
        category = "Soft Water"
    elif hardness <= 120:
        category = "Moderately Hard Water"
    elif hardness <= 180:
        category = "Hard Water"
    else:
        category = "Very Hard Water"

    print("Water Category:", category)

    # Additional Task
    print("\n--- HARDNESS CONTRIBUTION ---")

    temporary = float(input("Enter temporary hardness (mg/L): "))
    permanent = float(input("Enter permanent hardness (mg/L): "))

    if temporary < 0 or permanent < 0:
        print("Invalid hardness values!")

    else:
        total = temporary + permanent

        if total == 0:
            print("Percentage cannot be calculated.")

        else:
            temp_percent = (temporary / total) * 100
            perm_percent = (permanent / total) * 100

            print("\nTemporary Hardness:", temporary, "mg/L")
            print("Permanent Hardness:", permanent, "mg/L")

            print(f"Temporary Contribution: {temp_percent:.2f}%")
            print(f"Permanent Contribution: {perm_percent:.2f}%")

print("\n======================================")
print("          PROGRAM COMPLETED")
print("======================================")
