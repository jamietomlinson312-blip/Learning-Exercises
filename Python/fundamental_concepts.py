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

# Data types

# STRINGS

# Declared using single ''  double "" or triple ''' quotes:
name1 = 'John' 
name2 = "Doe"
name3 = ''' multi
line 
string'''

name1[2] # string are arrays of characters - accessing characters of a string using indexing (zero-indexed)

for char in name1: # looping through the string 'John' and printing each character
    print(char)

len(name1) # function to return the length of a string
print(len(name1))

if "oh" in name1: # checking if a substring is present in name1
    print("is present")
else:
    print("is not present")

slice = name3[5:10] # string slicing - creates new string with characters from 5 up to not including 10
slice = name3[:5] # slicing from first character up to not including index 5
slice = name3[-4:-1] # negative values start from the end of the string
print(slice)

# Some string methods

a = "hello" 
print(a.upper()) # convert to uppercase
b = "hello.  "
print(b.strip()) # remove whitespace at both ends
c = "hello world"
print(c.replace("h", "j")) # replace a string with another string
d = "a multi word string"
print(d.split()) # splits using whitespace as default separator, or specify the separator as an argument 
e, f = "combine", "strings"

# string concatenation

concat = e + f # joins the two strings, with no space - add space using + " " 
print(concat)

# f-strings, a way to combine strings and numbers

number = 40
text = "The number is"

fString = f'{text} {number}' # placeholders contain the variables
print(fString)
fString = f'{text} {number:.2f}' # using modifier to return number variable to 2 decimal places
print(fString)

# Escape characters using backslash \ , e.g \n for a newline

# BOOLEANS

True # or 
False

# can be assigned to variables

isTrue = True
isFalse = False

x = 5
y = 10
is_greater = x > y # evaluates to False
is_equal = x == y # evaluates to False

# logical operators

# and - returns True if both operands are True, else returns False
resultAnd = x > 3 and y == 10 # evaluates to True

# or - returns True if one operand is True, else returns False
resultOr = x > 3 or y > 20 # evaluates to True 

# not - returns the opposite boolean value
resultNot = not x ==5 # evaluates to False

# conditional statements

if x > y:
    print("x is greater") # code block only runs if conditional statement returns True - indentation defines scope in the code
elif x < y:
    print("x is less than")
else:
    print("x is equal to y")

# zero, empty strings, None and empty collections are treated as False

# boolean functions

def is_even(number):
    return number % 2 == 0 # takes a number and returns True if it is even (e.g %2 == 0)
result = is_even(6) # evaluates to True

bool()
bool("String")
bool(50) # returns True
bool("") # returns False

# Arithmetic operators

# + (addition)
# - (subtraction)
# * (multiplication)
# / (float division)
# // (integer division)
# % (modulus)
# ** (exponentiation)

# Assignment operators

# = (assignment)
# += (add to and assign)
# -= (subtract and assign)
# *= (multiply and assign)
# /= (float divide and assign)
# //= (floor divide and assign)
# %= (modulus and assign)
# **= (exponential and assign)

# Membership operators

# in - True if value found in a sequence
# not in - True if value is not found in a sequence

myList = [1,2,3,4]
notIn = 5 not in myList # evaluates to True
isIn = 1 in myList # evaluates to True

# Identity operators

# is - True if variables reference the same object
# is not - True if variables reference different objects

a = b = [1,2,3,4] 
a is b # evaluates to True

a = [1,2,3,4]
b = [1,2,3,4]
a is b # evaluates to False, even though two lists have identical values they are different objects

s = 5
f = s << 3 

# Bitwise operators

# & - bitwise AND
# | - bitwise OR
# ^ - exclusive OR
# ~ - bitwise NOT
# << - zero fill left shift
# >> - signed right shift

# LISTS - mutable, ordered sequences

myList = [1,2,3,4] # created using square brackets []
myList[0] # access first element (1) - lists are zero-indexed
myList[-1] # access last element 

# some list methods

myList.append(5) # adds 5 to the end of the list
myList.insert(0, 10) # inserts 10 at the specified index (0)
myList.remove(3) # removes the specified item (3)
myList.pop() # remove last element, or pass an argument to remove that specified value
myList.clear() # empties the list
myList[:3] # slices list from index 0 up to but not including 3
newList = myList[:] # makes a copy of myList and assigns to newList

# list operations
# concatenate using + (combine two or more lists)
# * - repitition 