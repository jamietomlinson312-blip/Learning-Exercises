# exercise to practice using modules in Python

import exchange_rates # importing from exchange_rates.py file

def main():
    USD = 1500
    EUR = USD * exchange_rates.USD_TO_EUR # accessing and using the variables from the imported module 
    GBP = USD * exchange_rates.USD_TO_GBP # USD is local scope (e.g within the function) but main() function can access variables from the exchange_rates module
    JPY = USD * exchange_rates.USD_TO_JPY
    print(f'EUR conversion: {EUR}, GBP conversion: {GBP}, JPY conversion: {JPY}') # outputting the converted values

if __name__ == "__main__":   # conditional ensures function is only called when the script is run directly
    main()