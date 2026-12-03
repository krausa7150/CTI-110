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
    """50% chance each turn to trigger a risky random trail encounter."""
    if random.randint(1, 2) != 1:
        return

    encounter = random.randint(1, 7)

    # 1. Stranded Jeep
    if encounter == 1:
        print("\n🚨 TRAIL ENCOUNTER: You spot a stranded Jeep stuck axle-deep in a muddy rut!")
        print("1. 🪝 Hook up the winch and pull them out (-8% Fuel, +250 pts, small risk of winch strain)")
        print("2. 👋 Give a polite wave and keep rolling (Safe)")
        ans = input("What do you do? (1 or 2): ")
        time.sleep(0.8)

        if ans == "1":
            rig["fuel"] -= 8
            rig["trail_points"] += 250
            if random.randint(1, 10) <= 3:
                rig["condition"] -= 12
                print("-> 💥 You got them out, but the sudden jerk bent your recovery mount! (-8% Fuel, -12% Cond, +250 pts)")
            else:
                print("-> 💪 Clean pull! They toss you a grateful Jeep wave. (-8% Fuel, +250 pts)")
        else:
            print("-> You ease past the rut and protect your fuel gauge.")

    # 2. Flash Flood Creek Crossing
    elif encounter == 2:
        print("\n🌊 TRAIL ENCOUNTER: A sudden flash flood has turned the creek crossing into rapids!")
        print("1. 💨 Send it across the rushing water! (50% chance: +10 mi & +300 pts | 50% chance: water damage!)")
        print("2. ⏳ Wait on the bank for the water to drop (-10% Fuel idling, Safe)")
        ans = input("What do you do? (1 or 2): ")
        time.sleep(0.8)

        if ans == "1":
            if random.randint(1, 2) == 1:
                rig["miles_traveled"] += 10
                rig["trail_points"] += 300
                print("-> 🔥 Water crested the hood, but your rig powered right through! (+10 miles, +300 pts)")
            else:
                rig["condition"] -= 25
                rig["fuel"] -= 10
                print("-> 💀 The current shoved you into a submerged boulder! (-25% Cond, -10% Fuel)")
        else:
            rig["fuel"] -= 10
            print("-> Smart call. You idled until the water dropped and crossed safely. (-10% Fuel)")

    # 3. Sketchy Cliffside Shortcut
    elif encounter == 3:
        print("\n⛰️ TRAIL ENCOUNTER: You spot a narrow, crumbling cliffside shelf that cuts off miles of trail!")
        print("1. 🧗 Hug the cliff edge and take the shortcut (50% chance: +12 mi & +350 pts | 50% chance: rock slide!)")
        print("2. 🌲 Stay on the main wooded trail (Safe)")
        ans = input("What do you do? (1 or 2): ")
        time.sleep(0.8)

        if ans == "1":
            if random.randint(1, 2) == 1:
                rig["miles_traveled"] += 12
                rig["trail_points"] += 350
                print("-> 🏆 White-knuckle driving, but you cleared the shelf without a scratch! (+12 miles, +350 pts)")
            else:
                rig["condition"] -= 28
                print("-> 💥 The outer edge gave way! You slammed down hard on your skid plates. (-28% Cond)")
        else:
            print("-> Better safe than sorry. You stick to the main trail.")

    # 4. Mountain Mudslide
    elif encounter == 4:
        print("\n🌧️ TRAIL ENCOUNTER: Heavy rain triggers a mudslide rolling down the ridge ahead!")
        print("1. 🔥 Gun it to beat the slide (-8% Fuel, +200 pts, 40% chance of getting clipped by debris)")
        print("2. 🛑 Reverse to high ground and wait it out (-12% Fuel, Safe)")
        ans = input("What do you do? (1 or 2): ")
        time.sleep(0.8)

        if ans == "1":
            rig["fuel"] -= 8
            rig["trail_points"] += 200
            if random.randint(1, 10) <= 4:
                rig["condition"] -= 20
                print("-> 💥 A rolling boulder clipped your rear quarter panel as you shot past! (-8% Fuel, -20% Cond, +200 pts)")
            else:
                print("-> 🏎️ You beat the slide by inches! Adrenaline is pumping. (-8% Fuel, +200 pts)")
        else:
            rig["fuel"] -= 12
            print("-> You backed up safely and waited for the ridge to settle. (-12% Fuel)")

    # 5. Unmarked Logging Road
    elif encounter == 5:
        print("\n🪵 TRAIL ENCOUNTER: An overgrown, unmarked logging road branches off to the left.")
        print("1. 🧭 Gamble on the logging road (60% chance: +10 mi & +200 pts | 40% chance: dead end & stumps)")
        print("2. 🗺️ Stick to the mapped trail (Safe)")
        ans = input("What do you do? (1 or 2): ")
        time.sleep(0.8)

        if ans == "1":
            if random.randint(1, 10) <= 6:
                rig["miles_traveled"] += 10
                rig["trail_points"] += 200
                print("-> 🎯 Jackpot! It's a smooth logging cut-through! (+10 miles, +200 pts)")
            else:
                rig["condition"] -= 18
                rig["fuel"] -= 8
                print("-> ❌ Dead end! Backing out in the dark, you nailed a hidden tree stump. (-18% Cond, -8% Fuel)")
        else:
            print("-> You stay on the main trail and avoid getting lost.")

    # 6. Massive Fallen Log
    elif encounter == 6:
        print("\n🪵 TRAIL ENCOUNTER: A massive fallen oak log completely blocks the trail!")
        print("1. 🪝 Hook up your tow strap and drag the log off the trail (-7% Fuel, +200 pts, small chance of strap snap)")
        print("2. 🚙 Try to crawl straight over the log (+5 mi, -15% Cond from undercarriage scrape)")
        ans = input("What do you do? (1 or 2): ")
        time.sleep(0.8)

        if ans == "1":
            rig["fuel"] -= 7
            rig["trail_points"] += 200
            if random.randint(1, 10) <= 3:
                rig["condition"] -= 10
                print("-> 💥 The log budged, but a branch whipped back and dented your bumper! (-7% Fuel, -10% Cond, +200 pts)")
            else:
                print("-> 💪 4-Lo did the work! You dragged the log clear of the trail. (-7% Fuel, +200 pts)")
        else:
            rig["miles_traveled"] += 5
            rig["condition"] -= 15
            rig["trail_points"] += 100
            print("-> 😖 Loud metal crunch on your skid plates, but you cleared the log! (+5 miles, -15% Cond, +100 pts)")

    # 7. Angry Mountain Bear (Instant Game Over if answered wrong!)
    else:
        print("\n🐻 TRAIL ENCOUNTER: A massive, angry grizzly bear steps onto the trail right in front of your rig!")
        print("1. 📯 Stay inside with windows rolled up, rev the engine, and lay on the horn")
        print("2. 🏃 Hop out of the rig and wave your arms to scare it off the trail")
        ans = input("What do you do? (1 or 2): ")
        time.sleep(0.8)

        if ans == "1":
            rig["fuel"] -= 6
            rig["trail_points"] += 250
            print("-> 🔊 Smart move! The horn and engine roar startled the bear back into the trees. (-6% Fuel, +250 pts)")
        else:
            rig["condition"] = 0
            rig["game_over_reason"] = "bear"
            print("-> 🐻💨 BAD CALL! The grizzly charged! You scrambled back inside, but it shredded your tires and radiator!")
            print("   Your trail run is IMMEDIATELY OVER!")

    time.sleep(1)


def play_turn(rig):
    """Runs a single turn on the trail and updates the rig dictionary."""
    # Check for a risky random encounter
    check_trail_encounter(rig)

    # Stop turn early if the encounter broke the rig or emptied the tank
    if rig["fuel"] <= 0 or rig["condition"] <= 0:
        return

    # Pick from 6 varied trail obstacles
    obstacles = [
        "🌊 Deep Mud Pit",
        "🪨 Jagged Boulder Field",
        "🌲 Tight Timber Mountain Climb",
        "🪵 Fallen Pine Tree Across the Trail",
        "⛰️ Steep Loose-Gravel Switchback",
        "🕳️ Deep Washed-Out Rut"
    ]
    obstacle = random.choice(obstacles)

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
        fuel_used = random.randint(14, 19) + rig["size_fuel_mod"] + psi_fuel_mod
        damage = max(0, random.randint(2, 8) + rig["size_damage_mod"] + psi_damage_mod)

        rig["miles_traveled"] += miles_gained
        rig["fuel"] -= fuel_used
        rig["condition"] -= damage
        rig["trail_points"] += 100

        print(f"🐢 You shifted your {rig['full_rig']} into 4-Lo and crawled over the {obstacle}!")
        print(f"   +{miles_gained} miles | -{fuel_used}% fuel | -{damage}% wear | +100 Trail Points")

    elif choice == "2":
        miles_gained = random.randint(12, 16)
        fuel_used = random.randint(11, 16) + rig["size_fuel_mod"] + psi_fuel_mod
        damage = max(0, random.randint(18, 32) + rig["size_damage_mod"] + psi_damage_mod)

        rig["miles_traveled"] += miles_gained
        rig["fuel"] -= fuel_used
        rig["condition"] -= damage
        rig["trail_points"] += 200

        print(f"🔥 You floored your {rig['full_rig']} through the {obstacle}! Mud and rocks flew everywhere.")
        print(f"   +{miles_gained} miles | -{fuel_used}% fuel | -{damage}% damage | +200 Trail Points")

    elif choice == "3":
        miles_gained = random.randint(4, 7)
        fuel_used = random.randint(8, 12) + rig["size_fuel_mod"] + psi_fuel_mod
        damage = max(0, random.randint(0, 4) + rig["size_damage_mod"] + psi_damage_mod)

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
        if rig.get("game_over_reason") == "bear":
            print(f"🐻 STATUS: GAME OVER - A grizzly bear ended {rig['driver_name']}'s trail run early!")
            badge = "🐻 BEAR BAIT (Stay Inside the Rig!)"
        elif rig["fuel"] == 0:
            print(f"⛽ STATUS: GAME OVER - {rig['driver_name']}'s {rig['full_rig']} ran out of gas deep in the woods!")
            badge = "🪝 STRANDED ROOKIE (Needs a Tow Strap)"
        else:
            print(f"💥 STATUS: GAME OVER - {rig['driver_name']}'s {rig['full_rig']} snapped an axle! Calling for a winch recovery.")
            badge = "🪝 STRANDED ROOKIE (Needs a Tow Strap)"

        final_score = rig["trail_points"]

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

    score_1 = 1650
    name_1 = "Rubicon_Rick (Red Jeep Wrangler JLU)"

    score_2 = 1400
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