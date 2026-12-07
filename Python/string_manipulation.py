# Python script that takes a string as input and performs various string manipulation operations based on user choice

options = ["Option 1: convert string to uppercase", "Option 2: convert string to lowercase", "Option 3: slice string", 
           "Option 4: calculate length", "Option 5: display each character on a new line"] # storing the options in a list
userInput = input("Enter a string: ...>") # prompt user input

for option in options: # looping through options variable to display the list of options
    print(option)
try:
     optionChoice = int(input("select option (1-5) : ...>"))
except: 
     print("Enter a numerical value") # error handling using try...except block
     exit()
if optionChoice > 5:
     print("enter a number between 1 and 5")
     exit()
if optionChoice == 1: # conditional statements based on user input choice
    print(userInput.upper())
elif optionChoice == 2:
    print(userInput.lower())
elif optionChoice == 3:
    startIndex = int(input("enter start index:"))
    if startIndex > (len(userInput)-1):
            print("enter valid index")
            exit()
    endIndex = int(input("enter end index"))
    if endIndex > (len(userInput)-1):
            print("enter valid index")
            exit()
    
    sliceString = userInput[startIndex:endIndex]
    print(sliceString)
elif optionChoice == 4:
     print("length of string ====>", (len(userInput)))
else:
     for char in userInput:
          print(char)



   


