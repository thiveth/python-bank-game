import json
import os
from random import randint


## Player | Attributes: Name, Money

# Check to see if path exists, if not create one

logged_in = False


class Database:
    def __init__(self):
        self.players = {}
        
        if os.path.exists("players.json"):
            with open("players.json", "r") as f:
                self.players = json.load(f)
        else:
            with open("players.json", "w") as f:
                json.dump({}, f)

    def logout(self):
        global logged_in
        tempVal = self.currentPlayer["name"]
        self.currentPlayer = None
        logged_in = False
        if self.currentPlayer == None:
            print(f"Successfully logged out of account [{tempVal}]!")

    
    def login(self, playerName):
        global logged_in
        if playerName in self.players:
            self.currentPlayer = self.players[playerName]
            logged_in = True
            print(f"Successfully logged in as {self.currentPlayer["name"]}")
        else:
            print("Invalid user!\n")

    def update_balance(self, playerName, newBalance):
        if logged_in and (playerName in self.players):
            prevBalance = self.currentPlayer["balance"]
            self.currentPlayer["balance"] = newBalance

            with open("players.json", "w") as f:
                json.dump(self.players, f, indent=2)
            
            print(f"{playerName}'s balance of \
                  {prevBalance} has been updated to \
                  {self.currentPlayer["balance"]}!")
            
        elif not logged_in and (playerName in self.players):
            prevBalance = self.players[playerName]["balance"]
            self.players[playerName]["balance"] = newBalance
            with open("players.json", "w") as f:
                json.dump(self.players, f, indent=2)

            print(f"{playerName}'s balance of \
                  {prevBalance} has been updated to \
                  {self.players[playerName]["balance"]}!")
        else:
            print("Player doesn't exist\n")


    def printAllPlayers(self):
        for i in self.players:
            print(f'Player Name: {self.players[i]["name"]} | Balance: {self.players[i]["balance"]}')

    def createPlayer(self, name, balance):

        if (name not in self.players) and (not logged_in) :
            self.players[name] = {"name": name, "balance": balance}

            with open("players.json", "w") as f:
                json.dump(self.players, f, indent=2)

            print(f'New player {self.players[name]} created!')
        else:
            print("You must be logged out to create a new player!\n")

    def stealMoney(self, playerName, opponentName):

        if playerName not in self.players or opponentName not in self.players:
            print("Error one or more users does not exist!")
        else: 
            local = self.players[playerName]
            opponent = self.players[opponentName]
            probability = randint(1, 3)
            if probability == 3:
                print(f'{local["name"]} successfully stole {opponent["balance"]} from {opponent["name"]}!')
                self.players[playerName]["balance"] += self.players[opponentName]["balance"]
                self.players[opponentName]["balance"] = 0
            else:
                print(f'{local["name"]} failed to steal {opponent["name"]}\'s money, he ended up losing his balance of {local["balance"]} to {opponent["name"]}!')
                self.players[opponentName]["balance"] += self.players[playerName]["balance"]
                self.players[playerName]["balance"] = 0

            with open("players.json", "w") as f:
                json.dump(self.players, f, indent=2)
                    


if __name__ == "__main__":
    db = Database()
    print("Welcome!\n[create] to create a new"
              "player\n[login] to login as a" 
              "player that exists\n[steal] to" \
              " steal money from a player\n[update]" \
              "to update balance for a player\n" \
              "[printp] to print all players\n[quit]" \
              "to quit the session")

    while True:
        choice = input(">")

        if choice == "quit":
            break
        elif choice == "create":
            name = input("Enter player name: ")
            balance = int(input("Enter player balance: "))
            db.createPlayer(name, balance)
        elif choice == "steal":
            if logged_in:
                victim = input("Enter victim: ")
                db.stealMoney(db.currentPlayer["name"], victim)
            else:
                player = input("Enter user who wants to steal: ")
                victim = input("Enter victim: ")
                db.stealMoney(player, victim)
        elif choice == "update":
            if logged_in:
                newBalance = int(input("Enter new balance: "))
                db.update_balance(db.currentPlayer["name"], newBalance)
            else:
                name = input("Enter name: ")
                newBalance = int(input("Enter new balance: "))
                db.update_balance(name, newBalance)
        elif choice == "printp":
            db.printAllPlayers()
        elif choice == "login":
            name = input("Enter player name: ")
            if name == "back":
                continue
            else:
                db.login(name)
        elif choice == "logout":
            if logged_in:
                db.logout()
            else:
                print("You are not logged in..")
                continue
        else:
            print("Enter a valid option!")
            continue













