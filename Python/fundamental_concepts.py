# A space for learning and practicing some basic Python concepts

# Examples of legal and illegal variable names

# myvar, my_var, _my_var, myVar, MYVAR, myvar2 - All legal variable names
# 2myvar, my-var, my var - All illegal variable names

import typing

a = 10
b = 20
def sum(x: int, y: int) -> int: # function that returns the value of the sum of x and y
    return x + y

print(sum(a, b)) # printing the return value of sum function, passing a and b as arguments

# Basic price checker: practicing the use of variables, indentation, conditional statements and comments in Python

ferrari = 200000 # creating two variables and assigning values to them
ford = 20000

if ferrari > ford: # conditional statement which checks which variable has the higher value and prints the name of the variable with the lower value
    print("ford cheaper than ferrari")
elif ferrari < ford:
    print("ferrari cheaper than ford")
else:
    print("variables have the same value")

# Assigning multiple variables

x,y,z = "var1", "var2", "var3" # comma-separated, assigns in the same order
x=y=z = "var1" # assigning same value to three variables

# Unpacking a collection

fruits = ["apple", "orange", "pear"] # list of values, unpacked into a,b,c variables
a,b,c = fruits
print(a) # Outputs "apple"

# Personal information card: practicing the use of variables and outputting data

name, age, city, hobby = "John Doe", int(30), "London", "Pianist" # Storing information in variables
# Output using print statement and f-string:
print(f'My name is {name}, I am {age}, I come from {city} and I am a {hobby}')

# Variable types
# Strings
# Declared using single '' or double "" quotes:
name = 'John' 
name = "Doe"

