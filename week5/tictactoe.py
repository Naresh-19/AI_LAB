
import math

board = [" "] * 9

def print_board():
    for i in range(0, 9, 3):
        print("|".join(board[i:i + 3]))
        if i < 6:
            print("-" * 5)

def check_winner(player):
    wins = [
        [0, 1, 2], [3, 4, 5], [6, 7, 8],
        [0, 3, 6], [1, 4, 7], [2, 5, 8],
        [0, 4, 8], [2, 4, 6]
    ]

    for w in wins:
        if all(board[i] == player for i in w):
            return True

    return False

def minimax(alpha, beta, is_max):
    if check_winner("X"):
        return 10

    if check_winner("O"):
        return -10

    if " " not in board:
        return 0

    if is_max:
        best = -math.inf

        for i in range(9):
            if board[i] == " ":
                board[i] = "X"

                score = minimax(alpha, beta, False)

                board[i] = " "

                best = max(best, score)
                alpha = max(alpha, best)

                if alpha >= beta:
                    break

        return best

    else:
        best = math.inf

        for i in range(9):
            if board[i] == " ":
                board[i] = "O"

                score = minimax(alpha, beta, True)

                board[i] = " "

                best = min(best, score)
                beta = min(beta, best)

                if alpha >= beta:
                    break

        return best

def best_move():
    best_score = -math.inf
    move = -1

    for i in range(9):
        if board[i] == " ":
            board[i] = "X"

            score = minimax(-math.inf, math.inf, False)

            board[i] = " "

            if score > best_score:
                best_score = score
                move = i

    return move

while True:
    print_board()

    move = best_move()
    board[move] = "X"

    if check_winner("X"):
        print_board()
        print("AI wins")
        break

    if " " not in board:
        print_board()
        print("Draw")
        break

    pos = int(input("Enter position (0-8): "))

    if pos < 0 or pos >= 9 or board[pos] != " ":
        print("Invalid move")
        board[move] = " "
        continue

    board[pos] = "O"

    if check_winner("O"):
        print_board()
        print("You win")
        break

    if " " not in board:
        print_board()
        print("Draw")
        break
