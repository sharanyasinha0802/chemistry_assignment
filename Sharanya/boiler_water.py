
# BT-101 ENGINEERING CHEMISTRY
# ASSIGNMENT 2
# BOILER WATER TREATMENT AND SOFTENING

# Function to accept valid numerical input
def get_input(message):
    while True:
        try:
            value = float(input(message))

            if value < 0:
                print("Please enter a positive value.")
            else:
                return value

        except ValueError:
            print("Invalid input! Enter a number.")


# PART 1: LIME-SODA CALCULATION
def lime_soda_calculation():

    print("\n===== LIME-SODA CALCULATION =====")

    volume = get_input("Enter water volume (in litres): ")

    if volume == 0:
        print("Water volume must be greater than zero.")
        return

    print("\nEnter salt concentrations in mg/L:")

    ca_bic = get_input("Calcium Bicarbonate Ca(HCO3)2: ")
    mg_bic = get_input("Magnesium Bicarbonate Mg(HCO3)2: ")
    ca_cl = get_input("Calcium Chloride CaCl2: ")
    mg_cl = get_input("Magnesium Chloride MgCl2: ")

    # Molecular weights in g/mol
    MW_CA_BIC = 162.11
    MW_MG_BIC = 146.34
    MW_CA_CL = 110.98
    MW_MG_CL = 95.21

    MW_LIME = 74.09
    MW_SODA = 105.99

    # Convert concentration into grams
    ca_bic_g = ca_bic * volume / 1000
    mg_bic_g = mg_bic * volume / 1000
    ca_cl_g = ca_cl * volume / 1000
    mg_cl_g = mg_cl * volume / 1000

    # Calculate moles
    ca_bic_moles = ca_bic_g / MW_CA_BIC
    mg_bic_moles = mg_bic_g / MW_MG_BIC
    ca_cl_moles = ca_cl_g / MW_CA_CL
    mg_cl_moles = mg_cl_g / MW_MG_CL

    # Lime requirement in moles
    lime_moles = (
        ca_bic_moles
        + 2 * mg_bic_moles
        + mg_cl_moles
    )

    # Soda requirement in moles
    soda_moles = ca_cl_moles + mg_cl_moles

    # Calculate chemical quantities in grams
    lime_required = lime_moles * MW_LIME
    soda_required = soda_moles * MW_SODA

    total_chemicals = lime_required + soda_required

    print("\n========== FINAL RESULTS ==========")

    print(f"Water Volume: {volume:.2f} litres")

    print(f"Lime Required: {lime_required:.2f} grams")

    print(f"Soda Required: {soda_required:.2f} grams")

    print(f"Total Chemical Requirement: {total_chemicals:.2f} grams")

    print("===================================")


# PART 2: WATER SOFTENING METHODS
def softening_methods():

    while True:

        print("\n===== WATER SOFTENING METHODS =====")

        print("1. Lime-Soda Process")
        print("2. Zeolite Process")
        print("3. Ion Exchange Process")
        print("4. Back to Main Menu")

        choice = input("\nEnter your choice: ")

        if choice == "1":

            print("\n--- LIME-SODA PROCESS ---")

            print("\nWorking Principle:")
            print("Lime and soda react with calcium and")
            print("magnesium salts to form insoluble precipitates.")

            print("\nAdvantages:")
            print("1. Economical for large-scale treatment.")
            print("2. Removes temporary and permanent hardness.")

        elif choice == "2":

            print("\n--- ZEOLITE PROCESS ---")

            print("\nWorking Principle:")
            print("Sodium zeolite exchanges sodium ions")
            print("with calcium and magnesium ions.")

            print("\nAdvantages:")
            print("1. Simple operation.")
            print("2. Produces softened water.")
            print("3. Easy regeneration.")

        elif choice == "3":

            print("\n--- ION EXCHANGE PROCESS ---")

            print("\nWorking Principle:")
            print("Ion exchange resins remove dissolved")
            print("positive and negative ions from water.")

            print("\nAdvantages:")
            print("1. Produces highly demineralized water.")
            print("2. Removes dissolved salts.")
            print("3. Suitable for high-purity water.")

        elif choice == "4":

            break

        else:

            print("Invalid choice! Please try again.")


# MAIN PROGRAM
def main():

    while True:

        print("\n======================================")
        print("     BOILER WATER TREATMENT SYSTEM")
        print("======================================")

        print("1. Calculate Lime Requirement")
        print("2. Calculate Soda Requirement")
        print("3. Display Total Chemical Requirement")
        print("4. Learn Water Softening Methods")
        print("5. Exit")

        choice = input("\nEnter your choice: ")

        if choice in ["1", "2", "3"]:

            # All three calculation options show
            # lime, soda and total requirements.
            lime_soda_calculation()

        elif choice == "4":

            softening_methods()

        elif choice == "5":

            print("\nThank you!")
            print("Program Completed Successfully.")
            break

        else:

            print("Invalid choice! Please select 1 to 5.")


# Execute the program
main()
