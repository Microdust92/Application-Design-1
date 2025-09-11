def continueToNext():
    input("--- Tap Enter to Continue ---")

def theBadEnd():
    print("Your choice had led you to a beast much greater than your skill, you could not win... Goodbye")
    raise SystemExit

def didNotAdventure():
    print("You chose to not adventure to a new land, Your home was crushed by an astroid. You failed to survive!")
    raise SystemExit

def surviveAdventure():
    print("You have managed to survive in this new world. Enjoy your new Home!")
    raise SystemExit

def getYesNo():
    while True:
        try:
            choice = input(question).strip().casefold()
            if choice in ("y", "n"):
                return choice
            else:
                print("Please enter 'y' or 'n'.")
        except Exception as e:
            print(f"Error: {e}. Try again.")

def getOption(prompt, options):
    options = [o.casefold() for o in options]
    while True:
        try:
            choice = input(question).strip().casefold()
            if choice in options:
                return choice
            else:
                print(f"Pleasechoose one of: {', '.join(options)}")
        except Exception as e:
            print(f"Error: {e}. Try again.")
            



print("Welcome to: Reborn in a New World")
continueToNext()
print("The world fades to black and suddenly a bright light appears. Your eyes open and you awaken to a new world.")
print("You have been Reborn! You are now in a world called Faefolk, a world of magic and must survive. You have some choice to make before you can start.")
continueToNext()

chooseAName = input("Do you want to pick a name? (y/n): ")

if chooseAName.casefold() == "n".casefold(): 
    print(" You ignored the naming process, a storm starts to brew outside...")
    didNotAdventure()
elif chooseAName.casefold() != "y".casefold():
    print("That doesn't make any sense but a storm has brewed outside...")
    didNotAdventure()

else:
    print("You have chosen to be select a name!")
    faeName = input("What shall your name be? (faename): ")
    print(f"Welcome to Faefolk world of magic {str(faeName)}!")
    continueToNext()



    faeSkillChoice = input("Now you must choose your life skill.(Magic or Sword): ")
    if faeSkillChoice.casefold() == "magic".casefold():
        print("You are have chosen the Magician class")
        continueToNext()

    elif faeSkillChoice.casefold() == "sword".casefold():
        print("You have chosen the Warrior class")
        continueToNext()
    
    elif faeSkillChoice.casefold() not in ("magic","sword"):
        print("With no skill selected survival has diminished greatly.")
        didNotAdventure()


    
print(f" Now that you have the {str(faeName)} and the {str(faeSkillChoice)}, class, it is time to set of on your Adventure to explore the world")
continueToNext()

print("You leave the house you were reborn into, there is a fork in the road going East and West.")

chooseThePath = input("Will you travel East or West?: ")

if chooseThePath.casefold() == "east".casefold():
    print("You have chosen to go East to the Forest.")
    continueToNext()

elif chooseThePath.casefold() == "west".casefold():
    print("You have chose to go west into the dark cave")
    theBadEnd()

else:
    theBadEnd()

print(" You have made it to the forest where a small monster appears")
fightToLive = input("Do you stay and fight? (y/n): ")

if fightToLive.casefold() == "n".casefold():
    print("You fleed and ended up in the dark cave...")
    theBadEnd()
elif fightToLive.casefold() != "y".casefold():
    print("Your indescision has led you to your end...")
    theBadEnd()
else:
    print(f"You have chosen to stay and fight! You use your {faeSkillChoice}")
    continueToNext()

print("You have made a direct hit and the monster is dead. You escape the forest and make it to the Village")
continueToNext()
surviveAdventure()


