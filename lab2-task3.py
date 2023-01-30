def cel_fah(temp_cel):
    temperature_fah = (temp_cel * 1.8) + 32

    return temperature_fah

input_temp = int(input("Type a temperature in C: "))

print("Temperature in F:", cel_fah(input_temp))

def condition(temp_f):
    if temp_f > 100:
        return "Warning: Heat Wave"
    elif temp_f >= 80:
        return "Hot"
    elif temp_f >= 41:
        return "Normal"
    elif temp_f >= 10:
        return "Cold"
    else:
        return "Very cold or invalid input"

print("Condition:", condition(cel_fah(input_temp)))
