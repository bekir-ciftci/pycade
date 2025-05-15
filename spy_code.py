import random
import time

def generate_code(length):
    digits = list("0123456789")
    random.shuffle(digits)
    return digits[:length]

def get_feedback(code, guess):
    correct = 0
    misplaced = 0

    for i in range(len(code)):
        if guess[i] == code[i]:
            correct += 1
        elif guess[i] in code:
            misplaced += 1

    return correct, misplaced

def is_valid_guess(guess, length):
    return (
        len(guess) == length and
        guess.isdigit() and
        len(set(guess)) == len(guess)
    )

def ai_guess(previous_guesses, length):
    # Simple AI: guess random non-repeated digits not used before
    while True:
        guess = ''.join(random.sample("0123456789", length))
        if guess not in previous_guesses:
            return guess

def select_settings():
    print("\n🎮 Choose Difficulty:")
    print("1 - Easy (3-digit, 10 tries)")
    print("2 - Medium (4-digit, 8 tries)")
    print("3 - Hard (5-digit, 6 tries)")

    while True:
        choice = input("Enter choice (1-3): ")
        if choice == '1':
            return 3, 10
        elif choice == '2':
            return 4, 8
        elif choice == '3':
            return 5, 6
        else:
            print("Invalid input.")

def confirm_choice(question):
    while True:
        response = input(question + " (y/n): ").lower()
        if response in ['y', 'n']:
            return response == 'y'
        print("Please enter 'y' or 'n'.")

def play_game():
    print("\n🔐 Welcome to SPY CODE – Ultimate Edition")
    code_length, attempts = select_settings()

    timer_enabled = confirm_choice("⏱️ Do you want to enable timer mode?")
    if timer_enabled:
        time_limit = code_length * 20
        print(f"🕒 You have {time_limit} seconds to crack the code.")

    ai_enabled = confirm_choice("🤖 Do you want to play against an AI Spy?")

    secret_code = generate_code(code_length)
    guess_history = []
    ai_guess_history = []
    start_time = time.time()

    print("\n🧠 Try to guess the secret code.")
    print("✅ Correct = right digit & right position")
    print("⚠️ Misplaced = digit in code but wrong position")

    player_attempts = attempts
    ai_attempts = attempts
    ai_found = False

    while player_attempts > 0:
        if timer_enabled and (time.time() - start_time > time_limit):
            print("\n💣 Time's up! You failed to crack the code.")
            break

        print(f"\nYou have {player_attempts} tries left.")
        guess = input(f"Enter your {code_length}-digit guess: ")

        if not is_valid_guess(guess, code_length):
            print("❌ Invalid guess. Use unique digits of correct length.")
            continue

        guess_history.append(guess)
        correct, misplaced = get_feedback(secret_code, guess)
        print(f"✅ Correct: {correct} | ⚠️ Misplaced: {misplaced}")

        if correct == code_length:
            print(f"\n🎉 You cracked the code: {''.join(secret_code)}")
            if ai_enabled and not ai_found:
                print("🏆 You beat the AI Spy!")
            return

        player_attempts -= 1

        # AI turn
        if ai_enabled and ai_attempts > 0:
            ai_try = ai_guess(ai_guess_history, code_length)
            ai_guess_history.append(ai_try)
            ai_correct, ai_misplaced = get_feedback(secret_code, ai_try)
            print(f"\n🤖 AI guessed: {ai_try} -> ✅ {ai_correct} | ⚠️ {ai_misplaced}")
            if ai_correct == code_length:
                print(f"\n💀 AI cracked the code: {''.join(secret_code)}")
                ai_found = True
                if player_attempts > 0:
                    print("😞 You lost to the AI.")
                return
            ai_attempts -= 1

    if not ai_enabled or not ai_found:
        print(f"\n💥 Mission Failed. The correct code was: {''.join(secret_code)}")

# Game loop
while True:
    play_game()
    if not confirm_choice("\n🔁 Play again?"):
        print("👋 Goodbye, Agent.")
        break
