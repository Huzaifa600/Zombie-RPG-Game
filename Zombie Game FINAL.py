import time
import random

zombieHealth = 100
health = 100
turns = 0

def np_attack(zombieHealth):
    zombieHealth = zombieHealth - 10
    print("BOOM! You just completed a normal move")
    return zombieHealth
    
def nz_attack(health):
    health = health - 10
    print("BOOM! The zombie just completed a normal move")
    return health

def sp_attack(zombieHealth):
    zombieHealth = zombieHealth - 20
    print("BOOM! You just completed a special move")
    return zombieHealth
    
def sz_attack(health):
    health = health - 20
    print("BOOM! The zombie just completed a special move")
    return health
    
def end(health, zombieHealth, turns):
    if health > zombieHealth:
        print("Well done! You defeated the zombie!")
    if health < zombieHealth:
        print("HA! You lost to a zombie!")
    print("\n\nYou took a number of,", turns, "tries")
    health = str(health)
    top(health, details)
    
    

def attack(zombieHealth, health, turns):
    
    special = 0
    while zombieHealth > 0 and health > 0:
        pTurn = input("Enter what move you would like : ")
        pTurn = pTurn.upper()
        if pTurn == "A":
            zombieHealth = np_attack(zombieHealth)
        elif pTurn =="S" and special <= 0:
            zombieHealth = sp_attack(zombieHealth)
            special = 3
        else:
            print("Inavlid input wait for the special cooldown or enter a valid key")
            continue
        print("\n\nThe Zombie has health of", zombieHealth, "HP")
        turns = turns + 1
        special = special - 1
        if zombieHealth > 0:
            zTurn = random.randint(1,10)
            if zTurn < 8:
                health = nz_attack(health)
            elif zTurn >= 8:
                health = sz_attack(health)
            else:
                continue
        print("\nYour health is", health,"HP")
    end(health, zombieHealth, turns)
                

def display(zombieHealth, health):
    
    print("\n\n\n\nHealth - ", health)
    print("Zombie's Health - ", zombieHealth)
    
    attack(zombieHealth, health, turns)
    
def top(health, details):
    score = open("healths.txt", "a")
    score.write(details + "-" + health + "\n")
    score.close()
    score = open("healths.txt", "r")
    lines = score.readlines()
    num_lines = len(lines)
    print("\nHere is the leaderboard")
    for i in range (0,num_lines):
        print(lines[i].strip())


def intro(zombieHealth, health):
    global details
    print("Hello, welcome to this game")
    details = input("Please enter your name")
    print("\nYou must kill the zombie")
    print("You can use the letter a to do a normal attack and the letter s to do a special attack.\nYou must take turns with the zombie to fight")
    print("A special move has a cooldown of 2 tries before it can be reused")
    display(zombieHealth, health)
intro(zombieHealth, health)




    
    