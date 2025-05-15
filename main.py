import subprocess

def show_menu():
    print("""
🎮 Welcome to the Game Center 🎮

Choose a game to play:
1️⃣  Black Jack 🃏
2️⃣  Dice Game 🎲
3️⃣  Hangman 🔤
4️⃣  Spy Code 🕵️
5️⃣  Tic Tac Toe ❌⭕
6️⃣  Exit ❌
""")

def main():
    games = {
        "1": "black_jack.py",
        "2": "dice_game.py",
        "3": "hangman.py",
        "4": "spy_code.py",
        "5": "tic_tac_toe.py"
    }

    while True:
        show_menu()
        choice = input("Enter the number of the game you want to play: ").strip()
        
        if choice in games:
            print(f"\n🚀 Launching {games[choice]}...\n")
            subprocess.run(["python3", games[choice]])
        elif choice == "6":
            print("👋 Exiting. Thanks for playing!")
            break
        else:
            print("❗ Invalid choice. Please try again.")

if __name__ == "__main__":
    main()
