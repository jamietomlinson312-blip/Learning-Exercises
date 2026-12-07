# Python script that suggests films based off user preferences.

print("===== Answer the following questions with yes (y) or no (n) =====")

answer1 = input("Do you like films with high-energy sequences and physical stunts?").lower() == "y"
answer2 = input("Do you like films with light-hearted themes and amusing dialogue?").lower() == "y"
answer3 = input("Do you like films with emotionally engaging storylines?").lower() == "y"
answer4 = input("Do you like films with frightening imagery?").lower() == "y"
answer5 = input("Do you like films with imaginary worlds or alternative realities?").lower() == "y"
answer6 = input("Do you like films with fast-paced storytelling?").lower() == "y"
answer7 = input("Do you like films with exaggerated characters?").lower() == "y"
answer8 = input("Do you like films with exploration of personal struggles?").lower() == "y"
answer9 = input("Do you like films with suspense and tension?").lower() == "y"
answer10 = input("Do you like films with futuristic technology or scientific concepts?").lower() == "y"

# conditional statements to choose genre and film

if answer1 and answer6: # chooses single genre if user chooses both traits of a genre
    print("genre ====> action")
    print("suggested film ====> Die Hard")
elif answer2 and answer7:
    print("genre ====> comedy")
    print("suggested film ====> The Hangover")
elif answer3 and answer8:
    print("genre ====> drama")
    print("suggested film ====> The Shawshank Redemption")
elif answer4 and answer9:
    print("genre ====> horror")
    print("suggested film ====> The Conjuring")
elif answer3 and answer8:
    print("genre ====> Science Fiction")
    print("suggested film ====> The Matrix")

# two-genre combinations 

elif (answer1 or answer6) and (answer2 or answer7):
    print("genre ====> action/comedy")
    print("suggested film ====> Rush Hour")
elif (answer1 or answer6) and (answer3 or answer8):
    print("genre ====> action/drama")
    print("suggested film ====> Gladiator")
elif (answer1 or answer6) and (answer4 or answer9):
    print("genre ====> action/horror")
    print("suggested film ====> Aliens")
elif (answer1 or answer6) and (answer5 or answer10):
    print("genre ====> action/science fiction")
    print("suggested film ====> Terminator 2: Judgement Day")
elif (answer2 or answer7) and (answer3 or answer8):
    print("genre ====> comedy/drama")
    print("suggested film ====> The Truman Show")
elif (answer2 or answer7) and (answer4 or answer9):
    print("genre ====> comedy/horror")
    print("suggested film ====> Shaun of the dead")
elif (answer2 or answer7) and (answer5 or answer10):
    print("genre ====> comedy/science fiction")
    print("suggested film ====> Ghostbusters")
elif (answer3 or answer8) and (answer4 or answer9):
    print("genre ====> drama/horror")
    print("suggested film ====> Black Swan")
elif (answer3 or answer8) and (answer5 or answer10):
    print("genre ====> drama/science fiction")
    print("suggested film ====> Interstellar")
elif (answer4 or answer9) and (answer5 or answer10):
    print("genre ====> horror/science fiction")
    print("suggested film ====> Alien")





