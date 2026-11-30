# A space for learning and practicing some basic Python concepts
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
