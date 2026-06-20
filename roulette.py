import random
from tabulate import tabulate
from time import sleep
import os

def clear():
    os.system("cls" if os.name == "nt" else "clear")



gun = [
    [1, "Smith & Wesson Model 642 Airweight", 5],
    [2, "Colt Python", 6],
    [3, "Ruger GP100", 7],
    [4, "Smith & Wesson Model 627", 8],
    [5, "Smith & Wesson Model 617", 10]
]

print("==== RUSSHIAN pyLETTE ====\n")
print("Which revolver are you interested in?\n")

print(tabulate(gun, headers=["Id", "Revolver", "Capacity"], tablefmt="fancy_grid"))

while True:
    try:
        selection = int(input(f"\nEnter revolver number (1-{len(gun)}): "))
        if selection not in range(1, 5):
            print("Try Again")
            continue
        
        break
    
    except ValueError:
        print("Try Again")


chosen = gun[selection - 1]


print(f"\n<Oponent> I see-")
sleep(0.5)
print(f"\n<Oponent> So this is your choice")
sleep(3)
print(f"\n<Oponent> Shall we begin?")
sleep(1)

clear()

print(f"\nYour oponent loads the gun with-")
sleep(1)

capacity = chosen[2]
bulletsInChamber = random.randrange(1, 3)


chaimber = []

for i in range(capacity):
    if i < bulletsInChamber:
        chaimber.append(1)
    else:
        chaimber.append(0)


print(f"\n{bulletsInChamber} bullets...")
sleep(2)


print(f"\nSpinning the chaimber...")
sleep(3)
random.shuffle(chaimber)

print(f"\nRevolver made a clicking noise.")
print(f"\nIt's ready-")
sleep(5)

clear()


who = random.random()

if who < 0.75:
    who = 1
else:
    who = 0


while True:
    if who == 1: 
        who = 0
        print(f"\nIt's your turn-")
        input("Pull the trigger!")
        sleep(2)
        if chaimber.pop() == 1:
            print(f"\nIt was your turn...")
            print(f"\nYou lost-")
            exit()
        else:
            print(f"\nYou hear an clicking sound...")
            print(f"\nYou lived")
    else:
        who = 1
        print(f"\nIt's your oponent turn")
        sleep(1)
        print(f"\nHe pulls the trigger")
        sleep(2)
        if chaimber.pop() == 1:
            print(f"\nYou can hear gun sound")
            print(f"\nYou won")
            exit()
        else:
            print(f"\nYou hear an clicking sound...")
            print(f"\nYour turn")
    sleep(1)
    clear()
