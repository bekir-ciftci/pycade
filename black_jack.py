import random

def create_deck():
    suits = ['♥️', '♦️', '♣️', '♠️']
    ranks = ['2', '3', '4', '5', '6', '7', '8', '9', '10', 'J', 'Q', 'K', 'A']
    deck = [(rank, suit) for suit in suits for rank in ranks]
    random.shuffle(deck)
    return deck

def card_emoji(rank):
    emojis = {
        'J': '🤴',
        'Q': '👸',
        'K': '👑',
        'A': '🂡'
    }
    return emojis.get(rank, rank)

def card_value(card):
    rank, _ = card
    if rank in ['J', 'Q', 'K']:
        return 10
    elif rank == 'A':
        return 11
    else:
        return int(rank)

def hand_value(hand):
    total = 0
    aces = 0
    for card in hand:
        val = card_value(card)
        total += val
        if card[0] == 'A':
            aces += 1
    while total > 21 and aces:
        total -= 10
        aces -= 1
    return total

def display_hand(hand, hide_first=False):
    if hide_first:
        return "❓, " + ' , '.join([f"{card_emoji(rank)}{suit}" for rank, suit in hand[1:]])
    else:
        return ' , '.join([f"{card_emoji(rank)}{suit}" for rank, suit in hand])

def play_blackjack():
    deck = create_deck()
    player_hand = [deck.pop(), deck.pop()]
    dealer_hand = [deck.pop(), deck.pop()]

    print("\n🃏 Welcome to Blackjack! 🃏\n")
    print("🤵 Dealer's hand:", display_hand(dealer_hand, hide_first=True))
    print("🧑 Your hand:", display_hand(player_hand))
    print("🧮 Your total:", hand_value(player_hand))

    # Spielerzug
    while True:
        move = input("👉 Do you want to Hit or Stand? (h/s): ").lower()
        if move == 'h':
            player_hand.append(deck.pop())
            print("\n🃏 You drew:", f"{card_emoji(player_hand[-1][0])}{player_hand[-1][1]}")
            print("🧑 Your hand:", display_hand(player_hand))
            total = hand_value(player_hand)
            print("🧮 Your total:", total)
            if total > 21:
                print("💥 Bust! You exceeded 21. You lose. 😞")
                return
        elif move == 's':
            print("✋ You stand. Dealer's turn.")
            break
        else:
            print("❗ Please enter 'h' or 's'.")

    # Dealerzug
    print("\n🤵 Dealer's hand:", display_hand(dealer_hand))
    while hand_value(dealer_hand) < 17:
        dealer_hand.append(deck.pop())
        print("🤵 Dealer draws:", f"{card_emoji(dealer_hand[-1][0])}{dealer_hand[-1][1]}")

    dealer_total = hand_value(dealer_hand)
    player_total = hand_value(player_hand)

    print("\n🤵 Dealer's total:", dealer_total)
    print("🧑 Your total:", player_total)

    if dealer_total > 21:
        print("🎉 Dealer busts! You win! 🥳")
    elif dealer_total == player_total:
        print("🤝 It's a tie!")
    elif dealer_total > player_total:
        print("🤵 Dealer wins! 😞")
    else:
        print("🎉 You win! Congratulations! 🥳")

if __name__ == "__main__":
    while True:
        play_blackjack()
        again = input("\n🔄 Play another round? (y/n): ").lower()
        if again != 'y':
            print("👋 Thanks for playing! Goodbye!")
            break
