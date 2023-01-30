# Change the data type of the following, display the output and explain your observations

#submit the output and your observations
#write down the names of your group members

#Completed by Kai and Helena

x = 12.88 #--> convert to integer
x = int(x)
print(x)

y = 10 #--> convert to boolean
y = bool(y)
print(y)

z = "Hello" #--> convert to boolean
z = bool(z)
print(z)

a = "True" #--> convert to boolean
a = bool(a)
print(a)

a = " " #--convert to boolean
a = bool(a)
print(a)

b = 7 #--> convert to a string and check the type 
b = str(b)
print(b, "type is:", type(b))

#Output:
#  12
#  True
#  True
#  True
#  True
#  7 type is: <class 'str'>


#Observations:
#First conversion to integer results in 12
#y, z, a, and a result in True for all
#b turns into a string and type() confirms <class 'str'>
#When there is data present inside of the variable, a boolean will always return true. Only situation when it isn't true is when there is no data - or "". Technically, we are inputting a string so as long as there is data in it it will be true. For variable y, it will only be false when the integer inputted is 0.  
