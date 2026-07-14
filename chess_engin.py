import chess
import random

def evaluate(board):
    if board.is_checkmate():
        return -9999 if board.turn == chess.WHITE else 9999
    return random.randint(-100, 100)

def get_ai_move(board, depth=3):
    best_move = None
    best_value = -float('inf')
    for move in board.legal_moves:
        board.push(move)
        value = minimax(board, depth - 1, False)
        board.pop()
        if value > best_value:
            best_value = value
            best_move = move
    return best_move

def minimax(board, depth, maximizing_player):
    if depth == 0 or board.is_game_over():
        return evaluate(board)
    if maximizing_player:
        max_eval = -float('inf')
        for move in board.legal_moves:
            board.push(move)
            eval = minimax(board, depth - 1, False)
            board.pop()
            max_eval = max(max_eval, eval)
        return max_eval
    else:
        min_eval = float('inf')
        for move in board.legal_moves:
            board.push(move)
            eval = minimax(board, depth - 1, True)
            board.pop()
            min_eval = min(min_eval, eval)
        return min_eval

board = chess.Board()
while not board.is_game_over():
    print(board)
    if board.turn == chess.WHITE:
        move = input("حرکت شما (مثلاً e2e4): ")
        try:
            board.push_san(move)
        except ValueError:
            print("حرکت نامعتبر!")
            continue
    else:
        ai_move = get_ai_move(board)
        board.push(ai_move)
        print("حرکت کامپیوتر:", ai_move)
print("نتیجه بازی:", board.result())