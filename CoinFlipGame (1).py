import random
import time

scoreMod = 0
score = 0
start = True
price = 5
price2 = 10
waitTime = 1

while True:
    if start:
        flip = input("Flip your coin (enter f to flip, s for shop): ")
        start = False
    if (flip == "f"):
        if (random.choice(["Heads", "Tails"]) == "Heads"):
            time.sleep(waitTime)
            score += (1 + scoreMod)
            print(f"Heads! Score: {score}")
            flip = input("Flip your coin (enter f to flip, s for shop): ")
        else:
            time.sleep(waitTime)
            print(f"Tails... Score: {score}")
            flip = input("Flip your coin (enter f to flip, s for shop): ")
    
    if (flip == "s"):
        print(f"Upgrades:\n\nMore score per flip... {price} score\nLess wait time... {price2} score")
        flip = input("\n\nEnter a number to purchase an upgrade (1 means first upgrade, 2 means second, etc)")
        if (flip == "1"):
            if (score >= price):
                print("Purchasing...")
                time.sleep(waitTime)
                scoreMod += 1
                score -= price
                price += 2
                print("Purchased!")
            else:
                print("You don't have enough score to do that!")
            flip = input("Type f to flip")
        
        if (flip == "2"):
            if (score >= price2):
                print("Purchasing...")
                time.sleep(waitTime)
                waitTime *= 0.5
                score -= price2
                price2 += 5
                print("Purchased!")
            else:
                print("You don't have enough score to do that!")
            flip = input("Type f to flip")
            
    if (flip != "f" and flip != "s"):
        print("\nType the right letter!")
        flip = input("\nType f to flip ")
            
    
    
    