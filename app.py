import random

def print_board(board):
    """Prints the current state of the Tic-Tac-Toe board."""
    print("\n")
    print(" " + board[0] + " | " + board[1] + " | " + board[2])
    print("-----------")
    print(" " + board[3] + " | " + board[4] + " | " + board[5])
    print("-----------")
    print(" " + board[6] + " | " + board[7] + " | " + board[8])
    print("\n")

def check_win(board, mark):
    """Checks if the given player (mark 'X' or 'O') has won."""
    # Check all 8 possible winning combinations (rows, columns, diagonals)
    return (
        # Rows
        (board[0] == mark and board[1] == mark and board[2] == mark) or
        (board[3] == mark and board[4] == mark and board[5] == mark) or
        (board[6] == mark and board[7] == mark and board[8] == mark) or
        # Columns
        (board[0] == mark and board[3] == mark and board[6] == mark) or
        (board[1] == mark and board[4] == mark and board[7] == mark) or
        (board[2] == mark and board[5] == mark and board[8] == mark) or
        # Diagonals
        (board[0] == mark and board[4] == mark and board[8] == mark) or
        (board[2] == mark and board[4] == mark and board[6] == mark)
    )

def is_board_full(board):
    """Checks if the board is full (a draw)."""
    return " " not in board

def get_player_move(board, player_mark):
    """Prompts the player for a move and ensures it is valid."""
    while True:
        try:
            # Player chooses a number 1-9 corresponding to the board positions
            move = int(input(f"Player {player_mark}, choose a position (1-9): "))
            
            # Convert 1-9 input to 0-8 list index
            index = move - 1 

            if 0 <= index <= 8 and board[index] == " ":
                return index
            else:
                print("That position is already taken or is out of range. Try again.")
        except ValueError:
            print("Invalid input. Please enter a number between 1 and 9.")

def play_game():
    """Main function to run the Tic-Tac-Toe game."""
    # The board is represented as a list of 9 strings (0-8 index)
    board = [" "] * 9 
    
    # Randomly decide who goes first
    current_player = random.choice(["X", "O"])
    
    print("Welcome to Tic-Tac-Toe!")
    print(f"Player {current_player} goes first.")
    print("The board positions correspond to the numbers 1 through 9:")
    # Display the guide for position numbers
    print(" 1 | 2 | 3 ")
    print("-----------")
    print(" 4 | 5 | 6 ")
    print("-----------")
    print(" 7 | 8 | 9 ")


    game_active = True
    while game_active:
        print_board(board)

        # 1. Get the player's move
        move_index = get_player_move(board, current_player)

        # 2. Update the board
        board[move_index] = current_player

        # 3. Check for a win
        if check_win(board, current_player):
            print_board(board)
            print(f"🎉 CONGRATULATIONS! Player {current_player} wins! 🎉")
            game_active = False
            continue # Exit the loop immediately

        # 4. Check for a draw
        if is_board_full(board):
            print_board(board)
            print("It's a DRAW!")
            game_active = False
            continue # Exit the loop immediately

        # 5. Switch players for the next turn
        current_player = "O" if current_player == "X" else "X"

    print("\nGame Over.")
    
# Start the game when the script is run
if __name__ == "__main__":
    play_game()