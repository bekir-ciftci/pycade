import random

def print_board(board):
    print()
    for row in board:
        print(' | '.join(row))
        print('-' * 9)
    print()

def check_winner(board, player):
    for i in range(3):
        if all(cell == player for cell in board[i]):
            return True
        if all(board[j][i] == player for j in range(3)):
            return True
    if all(board[i][i] == player for i in range(3)):
        return True
    if all(board[i][2 - i] == player for i in range(3)):
        return True
    return False

def is_board_full(board):
    return all(cell != ' ' for row in board for cell in row)

def get_player_move(name, symbol, board):
    while True:
        try:
            move = input(f"{name} ({symbol}), enter your move (row and column 1-3, e.g. '2 3'): ")
            row, col = map(int, move.split())
            if row < 1 or row > 3 or col < 1 or col > 3:
                print("❗ Please enter numbers between 1 and 3.")
                continue
            if board[row - 1][col - 1] != ' ':
                print("❗ That spot is already taken!")
                continue
            return row - 1, col - 1
        except ValueError:
            print("❗ Invalid input. Please enter two numbers separated by a space.")

def get_computer_move(board):
    available = [(r, c) for r in range(3) for c in range(3) if board[r][c] == ' ']
    move = random.choice(available)
    print(f"🤖 Computer chooses: {move[0] + 1} {move[1] + 1}")
    return move

def tic_tac_toe():
    print("🎉 Welcome to Tic Tac Toe! 🎉")
    mode = ''
    while mode not in ['1', '2']:
        mode = input("Choose mode: 1 = 2 players, 2 = play vs computer: ")

    if mode == '1':
        player1 = input("Enter name for Player 1 (X): ").strip() or "Player 1"
        player2 = input("Enter name for Player 2 (O): ").strip() or "Player 2"
    else:
        player1 = input("Enter your name (X): ").strip() or "Player"
        player2 = "Computer 🤖"

    board = [[' ' for _ in range(3)] for _ in range(3)]
    current_player, current_name = '❌', player1

    print_board(board)

    while True:
        if mode == '2' and current_name == "Computer 🤖":
            row, col = get_computer_move(board)
        else:
            row, col = get_player_move(current_name, current_player, board)

        board[row][col] = current_player
        print_board(board)

        if check_winner(board, current_player):
            print(f"🏆 {current_name} ({current_player}) wins! Congratulations! 🎉")
            break
        if is_board_full(board):
            print("🤝 It's a tie!")
            break

        # Spieler wechseln
        if current_player == '❌':
            current_player = '⭕'
            current_name = player2
        else:
            current_player = '❌'
            current_name = player1

if __name__ == "__main__":
    tic_tac_toe()
