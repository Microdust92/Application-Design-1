import tkinter as tk
from tkinter.scrolledtext import ScrolledText
import threading
import queue
import sys
import builtins
from colorama import Fore, Back, Style

# ---------- UI --------------------------
class TextRedirector:
    def __init__(self, text_widget: ScrolledText):
        self.text = text_widget

    def write(self, s: str):
        if not s:
            return
        
        self.text.after(0, lambda: (self.text.insert(tk.END, s), self.text.see(tk.END)))

    def flush(self):
        pass

# ---------- user input ----------------
class TkInput:
    def __init__(self, text_widget: ScrolledText, entry: tk.Entry, send_button: tk.Button):
        self.text = text_widget
        self.entry = entry
        self.send_button = send_button
        self.queue = queue.Queue()

        
        self.entry.bind("<Return>", self._on_submit)
        self.send_button.config(command=self._on_submit)

    def _on_submit(self, event=None):
        value = self.entry.get()
        self.entry.delete(0, tk.END)
        self.queue.put(value)

    def input(self, prompt=""):
        
        if prompt:
            print(prompt, end="")
        
        value = self.queue.get()
        
        print(value + "\n")
        return value

# ---------- game functions ----------
def game_main():
    

    
    score = 0

    def showScore():
        print(f"[Current Score: {score}]")

    def endScore():
        print(f"\nYour final score: \n\t{score} points")
        print("\n\tGame Over!!!")

    def continueToNext():
        print()
        input("<--- Tap Enter to Continue --->")
        print()

    def theBadEnd():
        print()
        print("Your choice had led you to a beast much greater than your skill, you could not win... Goodbye")
        print(f"\n\t\tYOU LOSE!!!")
        endScore()
        raise SystemExit

    def didNotAdventure():
        print()
        print("You chosen to not adventure to a new land, Your home was crushed by an astroid. You failed to survive!")
        print("\n\t\tYOU LOSE!!!")
        endScore()
        raise SystemExit

    def surviveAdventure():
        print()
        print("You have managed to survive in this new world. Enjoy your new Home!")
        print("\n\t\tYOU WIN!!!")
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
                



    print("█▓▒░░ Welcome to: Reborn in a New World ░░▒▓█")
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
        score -= 50
        showScore()
        theBadEnd()
        
    else:
        print()
        score -= 100
        showScore()
        didNotAdventure()


    print(" You have made it to the forest where a small monster appears")
    fightToLive = getYesNo("Do you stay and fight? (y/n): ")

    if fightToLive == "n":
        print("You fleed and ended up in the dark cave...")
        score -= 50
        showScore()
        theBadEnd()
        
    elif fightToLive == "y":
            if faeSkillChoice == "magic":
                print()
                print(f"You have chosen to stay and fight! You use your {faeSkillChoice} and shoot a fireball")
                score += 25
                showScore()
                continueToNext()
            else:
                print()
                print(f"You have chosen to stay and fight! You use your {faeSkillChoice} and lunge with a big swing of your sword")
                continueToNext()
                score += 25
                showScore()

    print("You have made a direct hit and the monster is dead. You escape the forest and make it to the Village")
    continueToNext()
    score += 1000
    surviveAdventure()

# ---------- App wiring ----------
def start_game():
    # Disable start while running
    start_btn.config(state=tk.DISABLED)
    clear_btn.config(state=tk.DISABLED)
    # Run the game in a background thread so the UI stays responsive
    def runner():
        try:
            game_main()
        except SystemExit:
            print("\n[Game ended]\n")
        except Exception as e:
            print(f"\n[Error] {e}\n")
        finally:
            # Re-enable buttons from main thread
            root.after(0, lambda: (start_btn.config(state=tk.NORMAL), clear_btn.config(state=tk.NORMAL)))
    threading.Thread(target=runner, daemon=True).start()

def clear_terminal():
    terminal.config(state=tk.NORMAL)
    terminal.delete("1.0", tk.END)
    terminal.config(state=tk.NORMAL)

# ---------- Build UI ----------
root = tk.Tk()
root.title("Reborn in a New World — Tk Terminal")

frame = tk.Frame(root)
frame.pack(padx=10, pady=10, fill="both", expand=True)

terminal = ScrolledText(frame, wrap=tk.WORD, height=24, width=90)
terminal.pack(fill="both", expand=True)

input_row = tk.Frame(frame)
input_row.pack(fill="x", pady=(8, 0))

entry = tk.Entry(input_row)
entry.pack(side="left", fill="x", expand=True, padx=(0, 8))

send_btn = tk.Button(input_row, text="Enter")
send_btn.pack(side="right")

buttons = tk.Frame(frame)
buttons.pack(fill="x", pady=(8, 0))

start_btn = tk.Button(buttons, text="Start / Restart Game", command=start_game)
start_btn.pack(side="left")

clear_btn = tk.Button(buttons, text="Clear", command=clear_terminal)
clear_btn.pack(side="left", padx=8)

# Hook up redirects and input patching
redir = TextRedirector(terminal)
sys.stdout = redir
sys.stderr = redir

tk_input = TkInput(terminal, entry, send_btn)
builtins.input = tk_input.input  # <-- This lets your existing code keep calling input()

# Focus the entry to start typing immediately
entry.focus_set()

root.mainloop()
