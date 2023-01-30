#Kai Gottschalk CSC 101 Lab 1

first = "Hello"

#Get name and birth year from user input using input() command
name = input("enter name of classmate: ")
year = int(input("enter birth year of classmate: "))

#Constant for current year, and subtraction to get age
currentyear = 2023
age = currentyear - year

print(name, "will be", age, "years old in", currentyear)

print(2**10)
print(6/3)
print(7/3)
print(7//3)
print(7%3)
print(20 + 5 * 2)
print(5 * 5 + 27//3 + 7)
print(5 * (5 + 27) // 3 + 7)
print(17.0 / 3.0)
print(17 / 3.0)

a = 2**3
b = 3**2
print(b)
c = a*b
print("Value of c:", c)

#a ends up as 8
#b ends up as 9
#c ends up as 72
#the ** operator basically is a ^, exponent.

a = 5
print("First value of a:", a)
b = a + 0.8
a = 1

print("Value of b:", b)
print("Value of a after modification:", a)

#Final value of a is 1
#Final value of b is 5.8
