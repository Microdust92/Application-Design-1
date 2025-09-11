from colorama import Fore, Back, Style

score = 0

def showScore():
    print(Fore.YELLOW + Back.WHITE + Style.BRIGHT +f"\t[Current Score: {score}]"+ Style.RESET_ALL)
    print(Fore.CYAN + Back.WHITE + Style.BRIGHT +"")

def endScore():
    print(Fore.YELLOW + Back.WHITE + Style.BRIGHT +f"\n    Your final score: \n\t{score} points"+ Style.RESET_ALL)
    print(Fore.RED + Back.WHITE + Style.BRIGHT +"\n\tGame Over!!!"+ Style.RESET_ALL)

def continueToNext():
    print()
    input(Fore.CYAN + Back.WHITE + Style.BRIGHT +"\t<--- Tap Enter to Continue --->")
    print()

def theBadEnd():
    print()
    print("Your choice had led you to a beast much greater than your skill, you could not win... Goodbye")
    print(Fore.RED + Back.WHITE + Style.BRIGHT + "\n\tYOU LOSE!!!"+ Style.RESET_ALL)
    endScore()
    raise SystemExit

def didNotAdventure():
    print()
    print("You chosen to not adventure to a new land, Your home was crushed by an astroid. You failed to survive!")
    print(Fore.RED + Back.WHITE + Style.BRIGHT +"\n\tYOU LOSE!!!"+ Style.RESET_ALL)
    endScore()
    raise SystemExit

def surviveAdventure():
    print()
    print("You have managed to survive in this new world. Enjoy your new Home!")
    print(Fore.RED + Back.WHITE + Style.BRIGHT +"\n\tYOU WIN!!!")
    endScore()

    raise SystemExit

def getYesNo(question):
    while True:
        try:
            choice = input(question).strip().casefold()
            if choice in ("y", "n"):
                return choice
            else:
                print("Please enter 'y' or 'n'.")
        except Exception as e:
            print(f"Error: {e}. Try again.")

def getOption(question, options):
    options_lower = [o.casefold() for o in options]
    while True:
        try:
            choice = input(question).strip().casefold()
            if choice in options_lower:
                return choice
            else:
                print(f"Please choose one of: {', '.join(options)}")
        except Exception as e:
            print(f"Error: {e}. Try again.")
            



print(Fore.MAGENTA + Back.WHITE + Style.BRIGHT +"█▓▒░░ Welcome to: Reborn in a New World ░░▒▓█")
# print("Welcome to: Reborn in a New World")
continueToNext()

print("The world fades to black and suddenly a bright light appears. Your eyes open and you awaken to a new world.")
print("You have been Reborn! You are now in a world called Faefolk, a world of magic and must survive. You have some choice to make before you can start.")
continueToNext()
showScore()

chooseAName = getYesNo("Do you want to pick a name? (y/n): ")

if chooseAName == "n": 
    print(" You ignored the naming process, a storm starts to brew outside...")
    print()
    didNotAdventure()


elif chooseAName != "y":
    print()
    print("That doesn't make any sense but a storm has brewed outside...")
    didNotAdventure()

else:
    print()
    print("You have chosen to select a name!")
    
    faeName = input("What shall your name be? : ").strip()
    if not faeName:
        faeName = "Nameless One"
    print()
    print(f"Welcome to Faefolk world of magic {str(faeName)}!")
    continueToNext()
    score += 10
    showScore()

    faeSkillChoice = getOption("Now you must choose your life skill.(Magic or Sword): ", ["magic", "sword"])
    if faeSkillChoice == "magic":
        print()
        print("You are have chosen the Magician class")
        continueToNext()
        score += 20
        showScore()

    elif faeSkillChoice == "sword":
        print()
        print("You have chosen the Warrior class")
        continueToNext()
        score += 20
        showScore()

    
print(f"Now that you have chosen the name {str(faeName)} and the {str(faeSkillChoice)} class, it is time to set of on your Adventure to explore the world")
continueToNext()
showScore()

print()
print("You leave the house you were reborn into, there is a fork in the road going East and West.")
print()

chooseThePath = getOption("Will you travel East or West or Home?: ", ["east", "west" , "Home"])

if chooseThePath == "east":
    print("You have chosen to go East to the Forest.")
    continueToNext()
    score += 50
    showScore()

elif chooseThePath == "west":
    print("You have chosen to go west into the dark cave")
    print()
    score -= 500
    showScore()
    theBadEnd()
    
else:
    print()
    score -= 1000
    showScore()
    didNotAdventure()


print(" You have made it to the forest where a small monster appears")
fightToLive = getYesNo("Do you stay and fight? (y/n): ")

if fightToLive == "n":
    print("You fleed and ended up in the dark cave...")
    score -= 500
    showScore()
    theBadEnd()
    
elif fightToLive == "y":
        if faeSkillChoice == "magic":
            print()
            print(f"You have chosen to stay and fight! You use your {faeSkillChoice} and shoot a fireball")
            score += 200
            showScore()
            continueToNext()
        else:
            print()
            print(f"You have chosen to stay and fight! You use your {faeSkillChoice} and lunge with a big swing of your sword")
            continueToNext()
            score += 200
            showScore()

elif fightToLive() == "y":
    if faeSkillChoice == "magic":
        print("1: fireball")
        print("2: lightning")
        print("3: waterball")
        print("4: wind strike")
        try:
            choice = int(input("Enter your choice: "))
            if choice == 1:
                faeSpell = fireball
            elif choice == 2:

    else faeSkillChoice =="sword":
        print("1: perry forward")
        print("2: do a running slash")
        print("3: complete a leaping strike")




print("You have made a direct hit and the monster is dead. You escape the forest and make it to the Village")
continueToNext()
score += 1000
surviveAdventure()


