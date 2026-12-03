# Script that generates a user profile based on user input and demonstrates string manipulation techniques.

# Input prompts

firstName = input("Enter first name: ")
lastName = input("Enter last name: ")
age = input("Enter age: ")
city = input("Enter city:")
occupation = input("Enter occupation: ")
linker = "a"

fullName = (firstName + " " + lastName).upper() # string concatenation

if occupation.startswith(("a", "e", "i", "o", "u")): # checks if occupation starts with a vowel and reassigns linker variable
    linker = "an"

profile = (f'Full Name: {fullName} \nUser age: {age} \nCity: {city}\nOccupation: {linker} \"{occupation}\"\n\n') # f-string to format output
print("\n\n" , "==== User Profile ====\n\n", profile)

