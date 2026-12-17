# Assignment 6: Wavelength to Frequency Conversion

c = 3 * 10**8

print("WAVELENGTH TO FREQUENCY CONVERSION")

try:
    wavelength = float(input("Enter wavelength in micrometres: "))

    if wavelength <= 0:
        print("Please enter a positive wavelength.")

    else:
        wavelength_m = wavelength * 1e-6
        wavelength_cm = wavelength * 1e-4

        frequency = c / wavelength_m
        wavenumber = 1 / wavelength_cm

        print("\n---------- RESULTS ----------")
        print("Wavelength =", wavelength, "micrometres")
        print("Frequency =", frequency, "Hz")
        print("Wavenumber =", wavenumber, "cm^-1")
        print("-----------------------------")

except ValueError:
    print("Please enter a valid number.")