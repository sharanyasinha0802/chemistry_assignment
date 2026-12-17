# Assignment 4: Polymer Classification and Identification System

polymers = {
    "PVC": {
        "type": "Thermoplastic",
        "monomer": "Vinyl Chloride",
        "properties": "Hard, durable, chemical resistant and good electrical insulator.",
        "applications": "Pipes, cable insulation, flooring and plastic fittings.",
        "biodegradable": "No"
    },

    "PMMA": {
        "type": "Thermoplastic",
        "monomer": "Methyl Methacrylate",
        "properties": "Transparent, lightweight, weather resistant and rigid.",
        "applications": "Aircraft windows, lenses, signs and optical materials.",
        "biodegradable": "No"
    },

    "Teflon": {
        "type": "Thermoplastic",
        "monomer": "Tetrafluoroethylene",
        "properties": "Non-stick, heat resistant, chemically inert and low friction.",
        "applications": "Non-stick cookware, chemical pipes and electrical insulation.",
        "biodegradable": "No"
    },

    "Nylon-6": {
        "type": "Thermoplastic",
        "monomer": "Caprolactam",
        "properties": "Strong, tough, abrasion resistant and flexible.",
        "applications": "Textiles, ropes, gears and engineering components.",
        "biodegradable": "No"
    },

    "Nylon-6,6": {
        "type": "Thermoplastic",
        "monomer": "Hexamethylene diamine and Adipic acid",
        "properties": "High strength, wear resistant, tough and heat resistant.",
        "applications": "Tyre cords, fabrics, bearings and machine parts.",
        "biodegradable": "No"
    },

    "Polyester": {
        "type": "Thermoplastic",
        "monomer": "Ethylene glycol and Terephthalic acid (PET)",
        "properties": "Strong, lightweight, wrinkle resistant and durable.",
        "applications": "Clothing, bottles, packaging and textile fibres.",
        "biodegradable": "No (conventional PET)"
    },

    "Phenol-formaldehyde resin": {
        "type": "Thermosetting",
        "monomer": "Phenol and Formaldehyde",
        "properties": "Hard, rigid, heat resistant and electrically insulating.",
        "applications": "Electrical switches, handles, adhesives and laminates.",
        "biodegradable": "No"
    },

    "Urea-formaldehyde resin": {
        "type": "Thermosetting",
        "monomer": "Urea and Formaldehyde",
        "properties": "Hard, rigid, scratch resistant and good electrical insulator.",
        "applications": "Plywood adhesives, furniture and electrical fittings.",
        "biodegradable": "No"
    },

    "Buna-N": {
        "type": "Elastomer (Synthetic rubber)",
        "monomer": "1,3-Butadiene and Acrylonitrile",
        "properties": "Oil resistant, flexible, durable and abrasion resistant.",
        "applications": "Oil seals, fuel hoses, gaskets and gloves.",
        "biodegradable": "No"
    },

    "Buna-S": {
        "type": "Elastomer (Synthetic rubber)",
        "monomer": "1,3-Butadiene and Styrene",
        "properties": "Elastic, tough, abrasion resistant and durable.",
        "applications": "Automobile tyres, footwear and conveyor belts.",
        "biodegradable": "No"
    }
}


def display_polymer(name):
    data = polymers[name]

    print("\n========== POLYMER DETAILS ==========")
    print("Polymer Name       :", name)
    print("Polymer Type       :", data["type"])
    print("Monomer(s)         :", data["monomer"])
    print("Important Properties:", data["properties"])
    print("Engineering Applications:", data["applications"])
    print("Biodegradable      :", data["biodegradable"])
    print("=====================================")


def main():
    while True:
        print("\n====================================")
        print(" POLYMER IDENTIFICATION SYSTEM")
        print("====================================")

        print("\nAvailable Polymers:")

        for i, name in enumerate(polymers.keys(), 1):
            print(i, ".", name)

        print("\n12. Identify Biodegradable Polymers")
        print("13. Exit")

        choice = input("\nEnter your choice: ")

        if choice.isdigit():
            choice = int(choice)

            if 1 <= choice <= len(polymers):
                name = list(polymers.keys())[choice - 1]
                display_polymer(name)

            elif choice == 12:
                print("\n===== BIODEGRADABILITY REPORT =====")

                biodegradable = [
                    name for name, data in polymers.items()
                    if data["biodegradable"].lower() == "yes"
                ]

                if biodegradable:
                    print("Biodegradable polymers:")
                    for name in biodegradable:
                        print("-", name)
                else:
                    print("No biodegradable polymers found")
                    print("in the given list.")

                print("\nNote: Conventional PET polyester")
                print("is considered non-biodegradable.")

            elif choice == 13:
                print("\nThank you for using the program!")
                break

            else:
                print("\nInvalid choice! Please select 1-13.")

        else:
            print("\nPlease enter a valid number!")


# Run the program
main()