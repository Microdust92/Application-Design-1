import random
import time

score = 0

def showScore():                      #  <--------------No Parameter-----------#3a
    print(f"\n\t[Current Score: {score}]")
    
def update_score(delta):              #  <--------------One Parameter-----------#3a
    global score
    score += delta 

def continueToNext():                 #  <--------------No Parameter-----------#3a
    input(f"\n\t<--- Enter to Continue --->\n")    

def getYesNo(question):               #  <--------------One Parameter-----------#3b
    while True:                       #  <-----------------While Loop------------#2b
        try:
            choice = input(question).strip().casefold()
            if choice in ("y", "n"):
                return choice
            else:
                print("Please enter 'y' or 'n'.")
        except Exception as e:
            print(f"Error: {e}. Try again.")

def getOption(question, options):         #  <---------------Multiple Parameter-------#3c
    options_lower = [o.casefold() for o in options]
    while True:                           #  <-----------------While Loop------------#2b
        try:
            choice = input(question).strip().casefold()
            if choice in options_lower:
                return choice
            else:
                print(f"Please choose one of: {', '.join(options)}")
        except Exception as e:
            print(f"Error: {e}. Try again.")
            
def letsTravelFurther(choice):            #  <---------------One Parameter-----------#3b
     if choice == "n":
        update_score(-25)
        print("\n\t You Have Given Up Your Chance to Adventure!")
        fallenEnd()
     elif choice != "y":
        update_score(-100)
        print("Your indecision has caused Bernie to go Home")
        showScore()
        fallenEnd()
        
     else:
         update_score(+25)
         print("\n You have made the choice to travel the World!")
         
def endGame(msg=None):                      #  <---------------default Parameter-----------#3f
    if msg:
        print((""))
    raise SystemExit
         
def fallenEnd():
    showScore()
    print("Bernie flew off course to a tribal land and was speared in the wing...\n\t Game Over!!!")
    raise SystemExit
    
def path(direction):
    if direction == "east":
        print(" Bernie made it to the Tropic Island of Palms. He notices a Griffin in the distance flying torward him...")
        friendOrFoe = getYesNo("Is this Griffin a friend(y) or foe(n)? (y/n): ")
        if friendOrFoe == "n":
            print("Bernie fires off a warning fireball! The Griffin veers off and  bows respectfully allowing passage to the island oasis.\n\t You win a happy place!")
            update_score(+25)
            showScore()
            endGame()
            
        else:
            print("Bernie keeps his distance and lands safely on a beach. Bernie breaks opena coconut and relaxes on the beach!\n\t You win a happy place!")
            update_score(+100)
            showScore()
            endGame()
            
    elif direction == "south":
        print("Bernie has landed near a cave in the Rainforest, he decides to travel inside!")
        torch = getYesNo("Light a torch? (y/n): ")
        if torch == "y":
            countdown(5)
            print("The torch reveals a giant serpent!")
            update_score(+25)
            if not bossBattle():
                print("\t Game Over")
                showScore()
                endGame()
        else:
            update_score(-50)
            print("\t You stubled into a tight pit and can't escape.\n\t Game Over")
            showScore()
            endGame()
    else:
        showScore()
        print("\t You've Lost...")
        
def countdown(n):
    if n <= 0:
        print("Hissssss!")
        time.sleep(1)
        return
    print(n)
    time.sleep(2) 
    countdown(n-1)
    
def heal(amount, /):                          #  <---------------Positional-only parameter-----------#4a
    if amount <1:
        return 0
    print(f"Bernie focuses and heals {amount} HP!")
    return amount
        
def bossBattle():                          #  <---------------Recursion-----------#4b
    bernie_hp = 50
    serpent_hp = 50
    MAX_HP = 50
    dodging = False
    result = None
    
    print("\t--- Boss Battle: Bernie vs. the Giant Serpent ---")
    
    while True:                     #  <---------------While Loop-----------#2b
        print(f"\n Bernie HP: {bernie_hp}   Serpent HP: {serpent_hp}")
        
        attackAction = getOption("Choose your move [fireball/claw/dodge/wind/heal]: ", 
                                 ["fireball", "claw", "dodge", "wind", "heal"])
        
        if attackAction =="fireball":
            damage = random.randint(10,15)
            serpent_hp -= damage
            print(f"Bernie casts Fireball for {damage} damage!")
        elif attackAction == "claw":
            damage = random.randint(6,12)
            serpent_hp -= damage
            print(f"Bernie slashes with claws for {damage} damage!")
        elif attackAction == "dodge":
            dodging = True
            print("Bernie prepares to dodge the next attack!")
        elif attackAction == "wind":
            if random.random() < 0.5:
                print("Wind Gust stuns the serpent! It loses its turn!")
                continue                        #  <---------------Continue Statement-----------#2d
            else:
                print("The wind fizzles... no stun.")
        elif attackAction =="heal":
            amount = random.randint(5, 10)
            gained = heal(amount)
            before_hp = bernie_hp
            bernie_hp = min(MAX_HP, bernie_hp + gained)
            actual_hp = bernie_hp - before_hp
            print(f"Bernie heals {actual_hp} HP. (HP now {bernie_hp})")
            continue     

            
        if serpent_hp <= 0:
            result = "win"
            break                           #  <---------------Break Statement-----------#2c
        
        serpent_turn = random.choice(["bite", "tail"])
        if serpent_turn == "bite":
            damage = random.randint(8,12); attack_name = "Bite"
            if dodging:
                reduced = max(1, damage // 2)
                print(f"The serpent uses {attack_name}, but Bernie dodges! Damage reduced to {reduced}. ")
                damage = reduced
                dodging = False
            else:
                print(f"The serpent uses {attack_name} for {damage} damage!")
            
            bernie_hp -= damage
            
            if bernie_hp <= 0:
                result = "lose"
                break
                              
        else:
            attack_name = "Tail Whip"
            print("The serpent uses Tail Whip, a two-hit combo!")
            for hit in range(2):            #  <---------------Nested Loop-----------#2e
                damage = random.randint(5,10) 
                if dodging:
                    reduced = max(1, damage // 2)
                    print(f" Hit{hit+1}: Bernie dodges! Damage reduced to {reduced}.")
                    damage = reduced
                    dodging = False
                else:
                    print(f" Hit {hit+1}: {damage} damage!")
                bernie_hp -= damage
                if bernie_hp <= 0:
                    result = "lose"
                    break                    #  <---------------Break Statement-----------#2c
                
            if bernie_hp <= 0:
                break                          #  <---------------Break Statement-----------#2c
            
    
    if result == "win":
        print("\n The serpent collapeses and Bernie wins!")
        update_score(+200)
        showScore()
        print("You continue through the cave and stumble across a forest Utopia of dancing Creatures")
        return True
    
    else:
        print("\n Bernie falls... The serpent triumphs.")
        update_score(-150)
        showScore()
        return False
    
    
        
    
            
#----------------- Story line-----------------


print("\nText Adventure: 2\n")
print("\tWelcome to High Flying Adventure\n\n")
continueToNext()

dragonIntro = ['a bird', 'black', 'a plane']
dragonDesc = ['bigger', 'red', 'Bernie the Dragon' ]
for flyingDragon, flyingDragon2 in zip(dragonIntro, dragonDesc): #  <-----------------For Loop w/tuples ----------- #1a
    print(f"It's {flyingDragon}, No it's {flyingDragon2}!")
    continueToNext()
    
choice = getYesNo ("Do you have a destination in mind? (y/n): ")
letsTravelFurther(choice)


print("Where should we go now?")

chooseDirection = input("What direction will you travel?(North, East, South): ").strip().casefold()

if chooseDirection == "north":
    update_score(-25)
    showScore()
    print("Bernie has flown into a freezing blizzard and must take refuge... He is hibernating. \n\t Game Over")
    endGame()
elif chooseDirection == "east":
    update_score(+50)
    print("Bernie has flown to the Tropic Islands")
    continueToNext()
    path(chooseDirection)
elif chooseDirection == "south":
    update_score(+50)
    print("Bernie has flown to the Rainforest of Colors!")
    continueToNext()
    path(chooseDirection)
    
else:
    update_score(-25)
    print("Bernie is tired from waiting, time for a nap... \n The End")
    endGame()
            
    

            
        
    
    
 
        
    

