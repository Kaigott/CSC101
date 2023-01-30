five_letters = input("Please enter a 5-letter word: ")

if len(five_letters) == 5:
    if five_letters[0] == five_letters[4] and five_letters[1] == five_letters[3]:
        print(five_letters, "is a palindrome!")
    else:
        print(five_letters, "is not a palindrone.")
else:
    print("Invalid input")
