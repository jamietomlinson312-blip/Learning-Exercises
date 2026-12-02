import random # importing the random module

random_number = random.randrange(1,3) # generates random number between 1 and 100 and assigns to random_number variable
print(random_number) 
print(type(random_number))  # int type
random_number_float = float(random_number) # converting to float type
print(type(random_number_float))
random_number_complex = complex(random_number) # converting to complex type
print(type(random_number_complex))