import random
 
total_energy = 50
 
 
def show_rules(game_name):
    if game_name == "mining":
        print("\n--- ASTEROID MINING RULES ---")
        print("One of five random events will happen each time you mine:")
        print("  +50 crystals | +/-100 crystals | -25 crystals | Lose all | Nothing")
        print("-----------------------------\n")
    elif game_name == "duel":
        print("\n--- ALIEN DUEL RULES ---")
        print("Bet crystals, then roll 10-sided dice (0 counts as 10).")
        print("Start with 2 dice, keep rolling to get close to 21 without going over.")
        print("Alien rolls last and must stop at 17+. Alien wins all ties except 21 (Plasma Blast!).")
        print("------------------------\n")
 
 
def roll_die():
    roll = random.randint(0, 9)
    return 10 if roll == 0 else roll
 
 
def asteroid_mining():
    global total_energy
    session_start = total_energy
    show_rules("mining")
 
    while True:
        print(f"\nCurrent Energy: {total_energy} crystals")
        input("Press Enter to mine...")
 
        result = random.choice(["earn_50", "random_100", "lose_25", "lose_all", "nothing"])
 
        if result == "earn_50":
            print("Massive crystal vein found! +50 crystals")
            total_energy += 50
        elif result == "random_100":
            change = random.choice([100, -100])
            print(f"Space anomaly! Crystals changed by {change}.")
            total_energy += change
        elif result == "lose_25":
            print("Equipment failure! -25 crystals.")
            total_energy -= 25
        elif result == "lose_all":
            print("CRITICAL FAILURE! You lost ALL your crystals!")
            total_energy = 0
        else:
            print("Nothing found. No change.")
 
        if total_energy < 0:
            total_energy = 0
 
        print(f"Energy now: {total_energy} crystals")
 
        if total_energy <= 0 or total_energy >= 300:
            break
        if input("\nKeep mining? (y/n): ").strip().lower() != "y":
            break
 
    print("\n===== MINING SESSION OVER =====")
    print(f"Earned this session : {total_energy - session_start} crystals")
    print(f"Total in pocket     : {total_energy} crystals\n")
 
 
def alien_duel():
    global total_energy
    show_rules("duel")
 
    while True:
        print(f"\nCurrent Energy: {total_energy} crystals")
 
        while True:
            try:
                bet = int(input("How many crystals do you want to bet? "))
                if 0 < bet <= total_energy:
                    break
                print(f"Enter a number between 1 and {total_energy}.")
            except ValueError:
                print("Please enter a whole number.")
 
        print("\n--- YOUR TURN ---")
        player_total = roll_die() + roll_die()
        print(f"Opening roll total: {player_total}")
 
        while player_total < 21 and input("Roll again? (y/n): ").strip().lower() == "y":
            new_roll = roll_die()
            player_total += new_roll
            print(f"Rolled {new_roll} --> Total: {player_total}")
 
        if player_total > 21:
            print(f"You BUSTED with {player_total}! Alien wins.")
            total_energy = max(0, total_energy - bet)
        else:
            if player_total == 21:
                print("*** PLASMA BLAST! You hit 21! ***")
 
            print("\n--- ALIEN'S TURN ---")
            alien_total = 0
            while alien_total < 17:
                alien_roll = roll_die()
                alien_total += alien_roll
                print(f"Alien rolled {alien_roll} --> Alien Total: {alien_total}")
 
            print(f"\nYour total: {player_total}  |  Alien total: {alien_total}")
 
            if alien_total > 21 or (player_total > alien_total) or (player_total == 21 == alien_total):
                print("YOU WIN this round!")
                total_energy += bet
            else:
                print("Alien wins this round!")
                total_energy = max(0, total_energy - bet)
 
        print(f"Crystals after round: {total_energy}")
 
        if total_energy <= 0 or total_energy >= 300:
            break
        if input("\nPlay another round? (y/n): ").strip().lower() != "y":
            break
 
    print("\n===== DUEL SESSION OVER =====")
    print(f"Total in pocket: {total_energy} crystals\n")
 
 
print("=" * 50)
print("   Welcome to CULVERHOUSE STATION X!")
print("=" * 50)
print("\nYou crash landed with 50 crystals. Collect 300 to escape.")
print("Hit 0 and the Aliens eat you for breakfast.\n")
 
while 0 < total_energy < 300:
    print(f"---------- MAIN MENU | Energy: {total_energy} ----------")
    print("1. Asteroid Mining")
    print("2. Alien Duel")
    print("3. Quit")
    choice = input("Select an activity: ").strip()
 
    if choice == "1":
        asteroid_mining()
    elif choice == "2":
        alien_duel()
    elif choice == "3":
        print("\nYou abandoned your mission. The Aliens found you... eventually.")
        break
    else:
        print("Invalid choice. Enter 1, 2, or 3.\n")
 
if total_energy >= 300:
    print("\n*** CONGRATULATIONS! You escaped Culverhouse Station X! ***")
elif total_energy <= 0:
    print("\n*** GAME OVER -- THE ALIENS ATE YOU FOR BREAKFAST ***")