def add(t1, t2):
    return t1+t2

def sub(t1, t2):
    return t1-t2

def mult(t1, t2):
    return t1*t2

def div(t1, t2):
    return t1/t2

op = input("Which operator? ")

term1 = int(input("Enter first term: "))
term2 = int(input("Enter second term: "))

if op == "+":
    print(add(term1, term2))
elif op == "-":
    print(sub(term1, term2))
elif op == "*":
    print(mult(term1, term2))
elif op == "/":
    if term2 == 0:
        print("Divide by zero error")
    else:
        print(div(term1, term2))
else: 
    print("Invalid operator")
