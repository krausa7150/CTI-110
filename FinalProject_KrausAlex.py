# Alex Kraus
# December 3, 2026
# Final Project: Text-Based Python Game (Mountain Trail 4x4)
# A text-based off-roading survival game where you customize a 4x4 rig,
# manage fuel, tire PSI, and vehicle condition, and compete on a leaderboard.

import random
import time


def display_banner():
    """Prints the Mountain Trail 4x4 ASCII banner and intro."""
    print("========================================================")
    print("            /\\        /\\        /\\                      ")
    print("           /  \\      /  \\      /  \\     /\\              ")
    print("          /    \\    /    \\    /    \\   /  \\             ")
    print("   ^  ^  /------\\  /------\\  /------\\ /----\\  ^  ^      ")
    print("  /|\\/|\\         \\/        \\/        \\       /|\\/|\\     ")
    print("   |  |   🚙 [o===o] MOUNTAIN TRAIL 4X4 [o===o] 🏔️ |  |  ")
    print("========================================================")
    print("🌲 Goal: Survive 50 miles of tight mountain woods trail!")
    print("🔧 Customize your rig, manage tire PSI, and climb the Leaderboard.\n")
    time.sleep(1)


def setup_rig():
    """Creates and returns the main player/rig dictionary based on user choices."""
    # 1. Ask for the player's name
    driver_name = input("Enter your Driver Name for the Leaderboard: ")
    if driver_name == "":
        driver_name = "Trail Boss"

    # 2. Customize Vehicle Color
    print("\n--- 🎨 CHOOSE YOUR RIG COLOR ---")
    print("1. Red (Classic Trail Red)")
    print("2. Sarge Green")
    print("3. Hydro Blue")
    print("4. Sting-Gray")
    color_choice = input("Pick a color (1-4): ")

    if color_choice == "2":
        rig_color = "Sarge Green"
    elif color_choice == "3":
        rig_color = "Hydro Blue"
    elif color_choice == "4":
        rig_color = "Sting-Gray"
    else:
        rig_color = "Red"

    # 3. Choose Vehicle / Generation (Size affects trail damage and fuel!)
    print("\n--- 🚙 CHOOSE YOUR OFF-ROAD RIG ---")
    print("1. Jeep Wrangler TJ 2-Door (Short wheelbase: Nimble, -2% damage on tight trails)")
    print("2. Jeep Wrangler JK Unlimited (Mid-size 4-Door: Balanced, standard wear & fuel)")
    print("3. Jeep Wrangler JLU 4-Door (Modern Overlander: Stable, +2% damage on tight trees)")
    print("4. Jeep Gladiator JT Pickup (Long wheelbase: High belly-drag risk! +6% damage, +3% gas)")
    print("5. Toyota Tacoma TRD Off-Road (Wide full-bed: Heavy trail risk! +5% damage, +2% gas)")
    rig_choice = input("Select your vehicle (1-5): ")

    if rig_choice == "1":
        rig_name = "Jeep Wrangler TJ 2-Door"
        size_damage_mod = -2
        size_fuel_mod = 0
    elif rig_choice == "2":
        rig_name = "Jeep Wrangler JK Unlimited"
        size_damage_mod = 0
        size_fuel_mod = 0
    elif rig_choice == "4":
        rig_name = "Jeep Gladiator JT"
        size_damage_mod = 6
        size_fuel_mod = 3
    elif rig_choice == "5":
        rig_name = "Toyota Tacoma TRD"
        size_damage_mod = 5
        size_fuel_mod = 2
    else:
        rig_name = "Jeep Wrangler JLU"
        size_damage_mod = 2
        size_fuel_mod = 0

    full_rig = f"{rig_color} {rig_name}"

    # 4. Air Down Tires Option
    print(f"\n🏁 Your {full_rig} is lined up at the trailhead!")
    air_choice = input("Air down tires to 15 PSI for better rock grip? (-4% damage, +2% gas per turn) (y/n): ")

    if air_choice == "y" or air_choice == "Y":
        aired_down = True
        print("-> 💨 Psssshhhh! Tires aired down to 15 PSI. Sidewalls are flexing nicely!\n")
    else:
        aired_down = False
        print("-> 🛞 Keeping street PSI (35 PSI). Watch out for sharp rocks and wheel slip!\n")

    time.sleep(1.2)

    # Main character/object dictionary whose values change throughout the game
    rig = {
        "driver_name": driver_name,
        "full_rig": full_rig,
        "miles_traveled": 0,
        "fuel": 100,
        "condition": 100,
        "trail_points": 0,
        "repair_kits": 1,
        "aired_down": aired_down,
        "size_damage_mod": size_damage_mod,
        "size_fuel_mod": size_fuel_mod
    }

    return rig


def build_progress_bar(miles, goal_miles):
    """Returns a visual trail progress bar string."""
    total_slots = 15
    progress = min(miles / goal_miles, 1.0)
    filled = int(progress * total_slots)
    remaining = total_slots - filled
    return f"[{'🌲' * filled}🚙{'-' * remaining}🏔️] {miles}/{goal_miles} mi"


def display_dashboard(rig, goal_miles):
    """Displays the current stats and live trail progress bar."""
    bar = build_progress_bar(rig["miles_traveled"], goal_miles)
    print("\n========================================================")
    print(f"🚙 Rig: {rig['full_rig']} | 🧰 Repair Kits: {rig['repair_kits']}")
    print(f"🗺️  Trail: {bar}")
    print(
        f"⛽ Fuel: {rig['fuel']}%  |  "
        f"🔧 Condition: {rig['condition']}%  |  "
        f"🏆 Points: {rig['trail_points']}"
    )
    print("========================================================")


def check_trail_encounter(rig):
    """25% chance each turn to encounter a stranded Jeep on the trail."""
    if random.randint(1, 4) == 1:
        print("\n🚨 TRAIL ENCOUNTER: You spot a stranded Jeep stuck axle-deep in a muddy rut!")
        print("1. 🪝 Hook up the winch and pull them out (-5% Fuel, +250 Trail Points)")
        print("2. 👋 Give a polite wave and keep rolling (No fuel lost)")
        help_choice = input("What do you do? (1 or 2): ")
        time.sleep(0.8)

        if help_choice == "1":
            rig["fuel"] -= 5
            rig["trail_points"] += 250
            print("-> 💪 Winch engaged! You pulled them right out. They toss you a grateful Jeep wave!")
            print("   (-5% Fuel | +250 Trail Points)")
        else:
            print("-> You ease past the rut and stay focused on your own fuel gauge.")
        time.sleep(1)


def play_turn(rig):
    """Runs a single turn on the trail and updates the rig dictionary."""
    # Check for random Stranded Jeep encounter
    check_trail_encounter(rig)

    # Stop turn early if winching ran the tank dry
    if rig["fuel"] <= 0:
        return

    # Pick a random trail obstacle
    obstacle_number = random.randint(1, 3)
    if obstacle_number == 1:
        obstacle = "🌊 Deep Mud Pit"
    elif obstacle_number == 2:
        obstacle = "🪨 Jagged Boulder Field"
    else:
        obstacle = "🌲 Tight Timber Mountain Climb"

    print(f"\n⚠️  AHEAD IN THE WOODS: {obstacle}!")
    print("1. 🐢 Shift into 4-Lo and crawl (Safe, burns more gas, +100 pts)")
    print("2. 🔥 Floor it in 2-High (Fast, heavy damage risk, +200 pts)")
    print("3. 🌿 Take the tight woods bypass (Low damage, slow gain, +50 pts)")
    print(f"4. 🧰 Pull over & use Repair Kit + Jerry Can ({rig['repair_kits']} left: +25% Cond, +15% Fuel)")

    choice = input("Choose your action (1, 2, 3, or 4): ")
    print("")
    time.sleep(0.8)

    # Calculate tire PSI modifiers for this turn
    if rig["aired_down"]:
        psi_damage_mod = -4
        psi_fuel_mod = 2
    else:
        psi_damage_mod = 0
        psi_fuel_mod = 0

    # Process player choice and update rig dictionary values
    if choice == "1":
        miles_gained = random.randint(7, 11)
        fuel_used = random.randint(13, 18) + rig["size_fuel_mod"] + psi_fuel_mod
        damage = max(0, random.randint(1, 6) + rig["size_damage_mod"] + psi_damage_mod)

        rig["miles_traveled"] += miles_gained
        rig["fuel"] -= fuel_used
        rig["condition"] -= damage
        rig["trail_points"] += 100

        print(f"🐢 You shifted your {rig['full_rig']} into 4-Lo and crawled over the {obstacle}!")
        print(f"   +{miles_gained} miles | -{fuel_used}% fuel | -{damage}% wear | +100 Trail Points")

    elif choice == "2":
        miles_gained = random.randint(12, 17)
        fuel_used = random.randint(10, 15) + rig["size_fuel_mod"] + psi_fuel_mod
        damage = max(0, random.randint(15, 28) + rig["size_damage_mod"] + psi_damage_mod)

        rig["miles_traveled"] += miles_gained
        rig["fuel"] -= fuel_used
        rig["condition"] -= damage
        rig["trail_points"] += 200

        print(f"🔥 You floored your {rig['full_rig']} through the {obstacle}! Mud and rocks flew everywhere.")
        print(f"   +{miles_gained} miles | -{fuel_used}% fuel | -{damage}% damage | +200 Trail Points")

    elif choice == "3":
        miles_gained = random.randint(4, 7)
        fuel_used = random.randint(7, 11) + rig["size_fuel_mod"] + psi_fuel_mod
        damage = max(0, rig["size_damage_mod"] + psi_damage_mod)

        rig["miles_traveled"] += miles_gained
        rig["fuel"] -= fuel_used
        rig["condition"] -= damage
        rig["trail_points"] += 50

        print(f"🌿 You squeezed your {rig['full_rig']} through the narrow woods bypass around the {obstacle}.")
        print(f"   +{miles_gained} miles | -{fuel_used}% fuel | -{damage}% branch scrapes | +50 Trail Points")

    elif choice == "4":
        if rig["repair_kits"] > 0:
            rig["repair_kits"] -= 1
            rig["condition"] = min(100, rig["condition"] + 25)
            rig["fuel"] = min(100, rig["fuel"] + 15)
            print(f"🧰 You pulled your {rig['full_rig']} onto a flat rock, wrenched on the suspension, and dumped in the Jerry Can!")
            print("   +25% Condition | +15% Fuel | 0 miles gained this turn.")
        else:
            print("❌ You already used your Trail Repair Kit and Jerry Can! You wasted 3% fuel looking in the trunk.")
            rig["fuel"] -= 3

    else:
        print("⚠️ Invalid gear selection! You idled on the trail and wasted 5% fuel.")
        rig["fuel"] -= 5

    time.sleep(1)


def show_final_report(rig, goal_miles):
    """Calculates final score, displays the Bragging Rights report, and returns final_score."""
    if rig["fuel"] < 0:
        rig["fuel"] = 0
    if rig["condition"] < 0:
        rig["condition"] = 0

    total_gas_used = 100 - rig["fuel"]

    print("\n⏳ Calculating your Trail Report...")
    time.sleep(1.5)

    print("\n--------------------------------------------------------")
    print("      /\\  /\\  🏁 TRAIL REPORT & BRAGGING RIGHTS 🏁 /\\  /\\ ")
    print("-----/--\\/--\\-------------------------------------/--\\/--\\")

    if rig["miles_traveled"] >= goal_miles and rig["fuel"] > 0 and rig["condition"] > 0:
        print(f"🏆 STATUS: VICTORY! {rig['driver_name']}'s {rig['full_rig']} conquered the mountain!")

        bonus_points = (rig["fuel"] * 5) + (rig["condition"] * 10) + (rig["size_damage_mod"] * 25)
        final_score = rig["trail_points"] + bonus_points

        if rig["condition"] >= 80 and rig["fuel"] >= 25:
            badge = "🥇 LEGENDARY TRAIL MASTER (Trail Rated Gold Badge)"
        elif rig["condition"] >= 55:
            badge = "🥈 SEASONED OVERLANDER (Trail Rated Silver Badge)"
        else:
            badge = "🥉 MUDDY SURVIVOR (Trail Rated Bronze Badge)"
    else:
        if rig["fuel"] == 0:
            print(f"⛽ STATUS: GAME OVER - {rig['driver_name']}'s {rig['full_rig']} ran out of gas deep in the woods!")
        else:
            print(f"💥 STATUS: GAME OVER - {rig['driver_name']}'s {rig['full_rig']} snapped an axle! Calling for a winch recovery.")

        final_score = rig["trail_points"]
        badge = "🪝 STRANDED ROOKIE (Needs a Tow Strap)"

    print("--------------------------------------------------------")
    print(f"Driver Name           : {rig['driver_name']}")
    print(f"Custom Trail Rig      : {rig['full_rig']}")
    print(f"Tires Aired Down      : {rig['aired_down']}")
    print(f"Total Distance Driven : {rig['miles_traveled']} miles")
    print(f"Net Gas Depleted      : {total_gas_used}% (Remaining Fuel: {rig['fuel']}%)")
    print(f"Remaining Condition   : {rig['condition']}%")
    print(f"Final Trail Score     : {final_score} points")
    print(f"Earned Reward Rank    : {badge}")
    print("--------------------------------------------------------")

    return final_score


def show_leaderboard(rig, final_score):
    """Displays the leaderboard with the player's rank."""
    time.sleep(1.5)
    print("\n========================================================")
    print("      🏆 MOUNTAIN WOODS OVERLANDING LEADERBOARD 🏆      ")
    print("========================================================")

    score_1 = 1850
    name_1 = "Rubicon_Rick (Red Jeep Wrangler JLU)"

    score_2 = 1550
    name_2 = "Moab_Mike (Sarge Green Wrangler TJ)"

    score_3 = 1200
    name_3 = "Muddy_Maya (Sting-Gray Tacoma TRD)"

    score_4 = 650
    name_4 = "Stock_Sam (Hydro Blue Gladiator JT)"

    player_entry = f"{rig['driver_name']} ({rig['full_rig']}) [YOU]"

    if final_score >= score_1:
        print(f"🥇 1st Place: {player_entry} - {final_score} pts [NEW TRAIL RECORD!]")
        print(f"🥈 2nd Place: {name_1} - {score_1} pts")
        print(f"🥉 3rd Place: {name_2} - {score_2} pts")
        print(f"   4th Place: {name_3} - {score_3} pts")
        print(f"   5th Place: {name_4} - {score_4} pts")
    elif final_score >= score_2:
        print(f"🥇 1st Place: {name_1} - {score_1} pts")
        print(f"🥈 2nd Place: {player_entry} - {final_score} pts")
        print(f"🥉 3rd Place: {name_2} - {score_2} pts")
        print(f"   4th Place: {name_3} - {score_3} pts")
        print(f"   5th Place: {name_4} - {score_4} pts")
    elif final_score >= score_3:
        print(f"🥇 1st Place: {name_1} - {score_1} pts")
        print(f"🥈 2nd Place: {name_2} - {score_2} pts")
        print(f"🥉 3rd Place: {player_entry} - {final_score} pts")
        print(f"   4th Place: {name_3} - {score_3} pts")
        print(f"   5th Place: {name_4} - {score_4} pts")
    elif final_score >= score_4:
        print(f"🥇 1st Place: {name_1} - {score_1} pts")
        print(f"🥈 2nd Place: {name_2} - {score_2} pts")
        print(f"🥉 3rd Place: {name_3} - {score_3} pts")
        print(f"   4th Place: {player_entry} - {final_score} pts")
        print(f"   5th Place: {name_4} - {score_4} pts")
    else:
        print(f"🥇 1st Place: {name_1} - {score_1} pts")
        print(f"🥈 2nd Place: {name_2} - {score_2} pts")
        print(f"🥉 3rd Place: {name_3} - {score_3} pts")
        print(f"   4th Place: {name_4} - {score_4} pts")
        print(f"   5th Place: {player_entry} - {final_score} pts")

    print("========================================================")


def main():
    """Main function that runs the entire game from start to finish."""
    goal_miles = 50

    display_banner()
    rig = setup_rig()

    # Main game loop
    while rig["miles_traveled"] < goal_miles and rig["fuel"] > 0 and rig["condition"] > 0:
        display_dashboard(rig, goal_miles)
        play_turn(rig)

    final_score = show_final_report(rig, goal_miles)
    show_leaderboard(rig, final_score)


if __name__ == "__main__":
    main()