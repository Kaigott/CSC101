def evenodd(x):
    if x%2 == 0:
        if x < 0:
            print(x, "is even and negative")
        else:
            print(x, "is even and positive")
    else:
        if x < 0:
            print(x, "is odd and negative")
        else: 
            print(x, "is odd and positive")

number = int(input("Type a number: "))
evenodd(number)
