
import math

def create_board():
    board = [["-" for _ in range(8)] for _ in range(8)]

    for r in range(3):
        for c in range(8):
            if (r + c) % 2 == 1:
                board[r][c] = "r"

    for r in range(5, 8):
        for c in range(8):
            if (r + c) % 2 == 1:
                board[r][c] = "b"

    return board

def print_board(board):
    print("\n  0 1 2 3 4 5 6 7")

    for r in range(8):
        print(r, " ".join(board[r]))

def is_king(piece):
    return piece in ("B", "R")

def is_mine(piece, player):
    if player == "b":
        return piece in ("b", "B")
    return piece in ("r", "R")

def is_enemy(piece, player):
    return piece != "-" and not is_mine(piece, player)

def promote(board, r, c):
    if board[r][c] == "b" and r == 0:
        board[r][c] = "B"
    elif board[r][c] == "r" and r == 7:
        board[r][c] = "R"

def directions(piece, player):
    if is_king(piece):
        return [(-1, -1), (-1, 1), (1, -1), (1, 1)]

    if player == "b":
        return [(-1, -1), (-1, 1)]

    return [(1, -1), (1, 1)]

def capture_dfs(board, r, c, player, fr, fc, moves):
    piece = board[r][c]
    found = False

    for dr, dc in directions(piece, player):
        nr, nc = r + dr, c + dc
        jr, jc = r + 2 * dr, c + 2 * dc

        if not (0 <= nr < 8 and 0 <= nc < 8):
            continue

        if not (0 <= jr < 8 and 0 <= jc < 8):
            continue

        if is_enemy(board[nr][nc], player) and board[jr][jc] == "-":
            found = True

            new_board = [row[:] for row in board]

            new_board[jr][jc] = new_board[r][c]
            new_board[r][c] = "-"
            new_board[nr][nc] = "-"

            promote(new_board, jr, jc)

            if new_board[jr][jc] != piece:
                moves.append((new_board, fr, fc, jr, jc))
            else:
                capture_dfs(
                    new_board, jr, jc, player,
                    fr, fc, moves
                )

    if not found:
        moves.append((board, fr, fc, r, c))

def generate_moves(board, player):
    captures = []

    for r in range(8):
        for c in range(8):
            if is_mine(board[r][c], player):
                capture_dfs(
                    board, r, c, player,
                    r, c, captures
                )

    if captures:
        return captures

    moves = []

    for r in range(8):
        for c in range(8):
            piece = board[r][c]

            if not is_mine(piece, player):
                continue

            for dr, dc in directions(piece, player):
                nr, nc = r + dr, c + dc

                if 0 <= nr < 8 and 0 <= nc < 8:
                    if board[nr][nc] == "-":
                        new_board = [row[:] for row in board]

                        new_board[nr][nc] = piece
                        new_board[r][c] = "-"

                        promote(new_board, nr, nc)

                        moves.append(
                            (new_board, r, c, nr, nc)
                        )

    return moves

def evaluate(board):
    score = 0

    for r in range(8):
        for c in range(8):
            piece = board[r][c]

            if piece == "b":
                score += 100 + (7 - r) * 5
            elif piece == "B":
                score += 175
            elif piece == "r":
                score -= 100 + r * 5
            elif piece == "R":
                score -= 175

    return score

def alpha_beta(board, depth, alpha, beta, player):
    moves = generate_moves(board, player)

    if not moves:
        if player == "b":
            return -10000
        return 10000

    if depth == 0:
        return evaluate(board)

    if player == "b":
        best = -math.inf

        for move in moves:
            score = alpha_beta(
                move[0], depth - 1,
                alpha, beta, "r"
            )

            best = max(best, score)
            alpha = max(alpha, best)

            if alpha >= beta:
                break

        return best

    best = math.inf

    for move in moves:
        score = alpha_beta(
            move[0], depth - 1,
            alpha, beta, "b"
        )

        best = min(best, score)
        beta = min(beta, best)

        if alpha >= beta:
            break

    return best

def best_move(board, depth):
    moves = generate_moves(board, "b")

    if not moves:
        return None

    best_score = -math.inf
    selected = moves[0]

    for move in moves:
        score = alpha_beta(
            move[0], depth - 1,
            -math.inf, math.inf, "r"
        )

        if score > best_score:
            best_score = score
            selected = move

    return selected

board = create_board()

while True:
    print_board(board)

    human_moves = generate_moves(board, "r")

    if not human_moves:
        print("AI wins")
        break

    print("Valid moves:")

    for move in human_moves:
        print(
            move[1], move[2],
            "to",
            move[3], move[4]
        )

    while True:
        try:
            values = input(
                "Enter fromRow fromCol toRow toCol: "
            ).split()

            if len(values) != 4:
                print("Enter exactly 4 numbers")
                continue

            fr, fc, tr, tc = map(int, values)

            selected = None

            for move in human_moves:
                if (move[1], move[2], move[3], move[4]) == (
                    fr, fc, tr, tc
                ):
                    selected = move
                    break

            if selected is None:
                print("Invalid move")
                continue

            break

        except ValueError:
            print("Enter valid integers")

    board = selected[0]

    if not generate_moves(board, "b"):
        print_board(board)
        print("You win")
        break

    ai_move = best_move(board, 4)

    if ai_move is None:
        print("You win")
        break

    board = ai_move[0]

    print(
        "AI move:",
        ai_move[1], ai_move[2],
        "to",
        ai_move[3], ai_move[4]
    )

    if not generate_moves(board, "r"):
        print_board(board)
        print("AI wins")
        break
