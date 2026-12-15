# A space for learning and practicing some basic Python concepts

# Examples of legal and illegal variable names

# myvar, my_var, _my_var, myVar, MYVAR, myvar2 - All legal variable names
# 2myvar, my-var, my var - All illegal variable names

import typing
import numpy as np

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

# TUPLES

# Tuples are ordered and immutable collection data type (cannot change its content), unlike lists
myTuple = (1,2,3,4) # create tuples with or without parentheses
myTuple = 1,2,3,4
oneItem = (1,) # need a comma after the item to create a tuple with one item
empty = () # empty tuple
myTuple[0] # access elements (zero-indexed)

# Tuple unpacking
a,b,c,d = myTuple # unpacking contents of myTuple into a,b,c,d variables

# iterating over a tuple with a 'for' loop
for e in myTuple:
    print(e) # loops through the tuple and prints each element

if 5 in myTuple:
    print("5 is in myTuple") # using membership operator to check if 5 is in the tuple
else:
    print("5 is not present")

# concatenation
newTuple = myTuple + oneItem # join two or more tuples together into a new tuple
print(newTuple) # outputs (1,2,3,4,1)

# slicing
slicedTuple = myTuple[:2] # create a new tuple from elements of myTuple
print(slicedTuple) # outputs (1,2)

# Tuple methods

# limited methods due to their immutability
myTuple.count(1)  # returns the number of times a specified value appears
myTuple.index(1) # returns the index of the first occurence of a specified value

# tuples typically used when you have a collection of items that should not change during program execution
# commonly used when function returns multiple values
def coordinates():
    return(1,2)
x,y = coordinates()
# x = 1 y = 2

# SETS

# Sets are unordered
# Set items are unchangeable, but you can add or remove new items

mySet = {"a","b","c","d"} # created using curly brackets
mySet.remove("a") # removes item, raises error if not present
mySet.discard("a") # removes item but doesn't raise an error if not present
mySet.add("e")  # adds "e" to the set

if "e" in mySet:
    print("e is in the set") # can use membership operators on sets

# set operations

# union() (or | ) and update() joins all items from both sets
# intersection() (or & ) keeps only the duplicates 
# difference() (or - ) keeps the items from the first set that are not in the other set(s)
# symmetric_difference() (or ^ ) keeps all items except the duplicates
# joining a set with a list or tuple results in a set
# using & operator only allows you to join sets with sets (unlike using intersection())

# frozen sets - immutable version of a set
frozenSet = frozenset({1,2,3,4}) # creates an immutable, frozen set

# frozen sets support all non-mutating operations of sets 

# DICTIONARIES

# Data stored and retrieved in key-value pairs

myDict = {} # create empty dictionary
myDict = {"name": "John", "age": 30, "city": "New York"} # dictionary with initial values
myDict["age"] # accessing the "age" key

# accessing items

myDict.get("age") # accessing using the .get method - returns None if not present, or can set a default value to return
myDict.keys() # returns a list of all the keys in the dictionary
myDict.values() # returns a list of all the values in the dictionary
myDict.items() # returns a list of tuples, containing each key-value pair
# check if key exists using 'in' keyword

# change items using myDict["New value"] = 10 or update() method, with dictionary or iterable object as argument

# remove items

myDict.pop("age") # removes specified key name
myDict.popitem() # removes the last inserted item 
# del myDict["age"] removes item with specified key name
myDict.clear() # empties the dictionary

# looping through a dictionary

for x in myDict: # loops through and returns the KEYS
    print(x)
for x in myDict.values(): # returns the VALUES
    print(x)
for x,y in myDict.items(): # returns the key-value pairs as a tuple
    print(x,y) 

# copy a dictionary using myDict.copy() or newDict = dict(myDict)

# dictionaries can contain nested dictionaries
# access nested items using myDict["key1"]["innerKey"] etc.
# loop through nested dictionaries with nested for loops

# FUNCTIONS

# defined using def keyword
def greet(name):
    print(f'Hello, {name}') # greet function takes one parameter (name) and outputs using an f-string

greet("John") # calling the 'greet' function and passing an argument
# greet("John", "Smith")  error- need to pass the correct number of arguments

# *args - arbitrary arguments if number of arguments is unknown

def myFunction(*names):
    print(names)
myFunction("John")
myFunction("John", "Smith") # both function calls work

# ** kwargs , arbitrary keyword arguments -  function receives a dictionary of arguments 

def newFunction(**numbers):
    print("The first number is" + numbers["one"]) # function accesses the dictionary of arguments
    print("the second number is " + numbers["two"])

newFunction(one = "first", two = "second")

# ARRAYS - need to import array library

# elements of an array must be of the same data type
myArray = array("i", [1,2,3,4]) # array restricted to integer data type

# import NumPy library 

arr = np.array([1,2,3,4]) # creating an array object (ndarray) using the array() function
arr[0] # access elements using indexing as with python Lists

# slicing
# [1:4] - element 1 up to not including 4
# [:4] - slice from first element to third
# can define the step like [start:end:step] - default is 1



