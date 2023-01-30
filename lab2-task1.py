income = int(input("Enter income: "))

def result(income, bracket):
    print("An income of", income, "places you in the", ((str(bracket*100))+str("%")), "income bracket. The tax on an income of", income, "is", (bracket*income))


if income <= 10275:
    result(income, 0.1)
elif income <= 41775:
    result(income, 0.12)
elif income <= 89075:
    result(income, 0.22)
elif income <= 170050:
    result(income, 0.24)
elif income <= 215950:
    result(income, 0.32)
elif income <= 539900:
    result(income, 0.35)
else:
    result(income, 0.37)
