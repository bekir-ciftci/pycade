import random

def roll():
    return random.randint(1, 6)

def print_dice(value):
    dice_art = {
        1: "[⚀]",
        2: "[⚁]",
        3: "[⚂]",
        4: "[⚃]",
        5: "[⚄]",
        6: "[⚅]"
    }
    print("You rolled:", dice_art[value])

# Game instructions
print("""
🎲 WELCOME TO THE MAGIC DICE GAME 🎲

Goal: Be the first player to reach the target score!
On your turn, roll the dice as many times as you like, but if you roll a 1, your turn ends and you earn 0 points for that turn.

Special Events:
- 🎉 Rolling a 6 gives you a bonus roll WITHOUT risk!
- 🍀 Scoring exactly 7 points in one turn gives you +3 bonus points!
- 😢 After rolling a 1 three times in total, you receive +5 pity points!
- 💀 Reaching exactly 44 points will subtract 4 points from your score.
- 💪 If you're the leader, you must roll TWO dice and take the LOWER value.
- 🔥 If you're within 5 points of the leader, your next turn is worth double points.
- 🌪 At the start of each round, a random global event may occur (double points, half points, etc.)

Good luck and have fun!
""")

# Get number of players
while True:
    players = input("Enter the number of players (2 - 4): ")
    if players.isdigit():
        players = int(players)
        if 2 <= players <= 4:
            break
        else:
            print("Please enter a number between 2 and 4.")
    else:
        print("Invalid input, try again.")

# Get custom max score
while True:
    max_score_input = input("Enter the score required to win (minimum 10): ")
    if max_score_input.isdigit():
        max_score = int(max_score_input)
        if max_score >= 10:
            break
        else:
            print("The score must be at least 10.")
    else:
        print("Invalid input. Please enter a number.")

# Player names
player_names = []
for i in range(players):
    name = input(f"Enter name for Player {i + 1}: ")
    player_names.append(name.strip() or f"Player {i + 1}")

# Initialize scores and trackers
players_scores = [0 for _ in range(players)]
ones_counter = [0 for _ in range(players)]
double_next_round = [False for _ in range(players)]

# Main game loop
while max(players_scores) < max_score:
    # Global event
    global_event = random.choice(["double points", "half points", "extra turn", "no effect"])
    print(f"\n🌟 GLOBAL EVENT: {global_event.upper()}! 🌟")

    extra_turn_idx = None
    if global_event == "extra turn":
        extra_turn_idx = random.randint(0, players - 1)
        print(f"🎁 {player_names[extra_turn_idx]} receives an extra turn!")

    for player_idx in range(players):
        repeat_turns = 2 if player_idx == extra_turn_idx else 1
        for _ in range(repeat_turns):
            print(f"\n🎲 {player_names[player_idx]}'s turn! 🎲")
            print("Your total score is:", players_scores[player_idx], "\n")
            current_score = 0

            leader_score = max(players_scores)
            leader_idx = players_scores.index(leader_score)
            is_leader = player_idx == leader_idx

            # Last Chance logic
            if not is_leader and leader_score - players_scores[player_idx] <= 5:
                double_next_round[player_idx] = True
                print("🔥 Last Chance activated! Your next turn will score double!")

            while True:
                should_roll = input("Roll the dice? (y/n): ")
                if should_roll.lower() != "y":
                    break

                if is_leader:
                    print("😬 You're the leader! You must roll two dice and take the lower value.")
                    value1 = roll()
                    value2 = roll()
                    value = min(value1, value2)
                    print(f"You rolled {value1} and {value2}. Final roll: {value}")
                else:
                    value = roll()

                print_dice(value)

                if value == 1:
                    ones_counter[player_idx] += 1
                    print("You rolled a 1! Turn over.")
                    current_score = 0
                    break
                elif value == 6:
                    print("🎉 Lucky Six! Bonus roll without risk!")
                    current_score += 6
                    bonus = roll()
                    print_dice(bonus)
                    if bonus != 1:
                        current_score += bonus
                else:
                    current_score += value

                print("Current round score:", current_score)

            # Lucky Seven bonus
            if current_score == 7:
                print("🍀 Lucky Seven! You gain +3 bonus points!")
                current_score += 3

            # Apply global event effects
            if global_event == "double points":
                current_score *= 2
                print("🌟 Global Effect: Points doubled!")
            elif global_event == "half points":
                current_score //= 2
                print("🌪️ Global Effect: Points halved!")

            # Apply Last Chance
            if double_next_round[player_idx]:
                current_score *= 2
                print("🔥 Last Chance: Points doubled!")
                double_next_round[player_idx] = False

            players_scores[player_idx] += current_score

            # Cursed 44 penalty
            if players_scores[player_idx] == 44:
                print("💀 Cursed 44! You lose 4 points!")
                players_scores[player_idx] -= 4

            # Unlucky streak reward
            if ones_counter[player_idx] == 3:
                print("😢 3 total rolls of 1 — you get +5 pity points!")
                players_scores[player_idx] += 5
                ones_counter[player_idx] = 0

            print(f"{player_names[player_idx]}'s total score is now: {players_scores[player_idx]}")
            print("-" * 30)

    # Scoreboard
    print("\n📊 Current Scores:")
    for name, score in zip(player_names, players_scores):
        print(f"{name}: {score}")
    print("=" * 40)

# Declare winner
max_score_value = max(players_scores)
winning_idx = players_scores.index(max_score_value)
print(f"\n🏆 {player_names[winning_idx]} wins with {max_score_value} points! Congratulations! 🏆")
