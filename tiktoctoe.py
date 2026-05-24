import random

def print_board(board):
    """Display the tic tac toe board."""
    print("\n")
    print("CURRENT BOARD:")
    for i in range(3):
        print(f" {board[i][0]} | {board[i][1]} | {board[i][2]} ")
        if i < 2:
            print("-----------")
    print("\n")

def print_position_reference():
    """Display the position numbers reference."""
    print("\nPOSITION NUMBERS:")
    print(" 0 | 1 | 2 ")
    print("-----------")
    print(" 3 | 4 | 5 ")
    print("-----------")
    print(" 6 | 7 | 8 ")
    print("\n")

def get_available_moves(board):
    """Return list of available positions."""
    moves = []
    for i in range(3):
        for j in range(3):
            if board[i][j] == " ":
                moves.append((i, j))
    return moves

def check_winner(board, player):
    """Check if the player has won."""
    # Check rows
    for row in board:
        if all(cell == player for cell in row):
            return True
    
    # Check columns
    for col in range(3):
        if all(board[row][col] == player for row in range(3)):
            return True
    
    # Check diagonals
    if all(board[i][i] == player for i in range(3)):
        return True
    if all(board[i][2-i] == player for i in range(3)):
        return True
    
    return False

def check_draw(board):
    """Check if the board is full."""
    for row in board:
        if " " in row:
            return False
    return True

def minimax(board, depth, is_maximizing):
    """Minimax algorithm for AI."""
    if check_winner(board, "O"):
        return 10 - depth
    if check_winner(board, "X"):
        return depth - 10
    if check_draw(board):
        return 0
    
    if is_maximizing:
        best_score = -float('inf')
        for i, j in get_available_moves(board):
            board[i][j] = "O"
            score = minimax(board, depth + 1, False)
            board[i][j] = " "
            best_score = max(score, best_score)
        return best_score
    else:
        best_score = float('inf')
        for i, j in get_available_moves(board):
            board[i][j] = "X"
            score = minimax(board, depth + 1, True)
            board[i][j] = " "
            best_score = min(score, best_score)
        return best_score

def best_move(board):
    """Find the best move for the AI."""
    best_score = -float('inf')
    move = None
    
    for i, j in get_available_moves(board):
        board[i][j] = "O"
        score = minimax(board, 0, False)
        board[i][j] = " "
        
        if score > best_score:
            best_score = score
            move = (i, j)
    
    return move

def play_game():
    """Main game loop."""
    board = [[" " for _ in range(3)] for _ in range(3)]
    human = "X"
    ai = "O"
    
    print("=" * 20)
    print("   TIC TAC TOE GAME")
    print("=" * 20)
    print("You are X, Computer is O")
    print("\nPositions on board:")
    print(" 0 | 1 | 2")
    print("-----------")
    print(" 3 | 4 | 5")
    print("-----------")
    print(" 6 | 7 | 8")
    
    while True:
        print_board(board)
        print_position_reference()
        
        # Human move
        while True:
            try:
                pos = int(input("Enter position (0-8): "))
                if pos < 0 or pos > 8:
                    print("Invalid position! Enter 0-8.")
                    continue
                i, j = pos // 3, pos % 3
                if board[i][j] != " ":
                    print("Position already taken!")
                    continue
                break
            except ValueError:
                print("Invalid input! Enter a number 0-8.")
        
        board[i][j] = human
        
        if check_winner(board, human):
            print_board(board)
            print("🎉 You won! Congratulations!")
            break
        
        if check_draw(board):
            print_board(board)
            print("🤝 It's a draw!")
            break
        
        # AI move
        print("Computer is thinking...")
        ai_move = best_move(board)
        if ai_move:
            board[ai_move[0]][ai_move[1]] = ai
        
        if check_winner(board, ai):
            print_board(board)
            print("😔 Computer won! Game Over.")
            break
        
        if check_draw(board):
            print_board(board)
            print("🤝 It's a draw!")
            break

def main():
    """Main function."""
    while True:
        play_game()
        
        response = input("\nDo you want to play again? (yes/no): ").lower()
        if response not in ["yes", "y"]:
            print("Thanks for playing! Goodbye!")
            break

if __name__ == "__main__":
    main()
