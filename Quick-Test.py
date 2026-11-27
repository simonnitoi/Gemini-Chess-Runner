import chess
import chess.pgn
import importlib
Gemini = importlib.import_module("Gemini-API-Caller")

board = chess.Board()

# << YOU PLAY IT >>
while True:
    playerSide = input("\"w\" or \"b\" -> ")
    if playerSide == "w" or playerSide == "b":
        break

if (playerSide == "b") and (board.turn == chess.WHITE):
    calc = list(board.legal_moves)[0].uci()
    if len(list(board.legal_moves)) > 1:
        for t in ["MEDIUM","LOW"]:
            try:
                move = Gemini.Call_Chess(board.fen(),think=t)
                board.push_uci(move)
                board.pop()
                calc = move
                break
            except:
                pass
    board.push_uci(calc)

if (playerSide == "w") and (board.turn == chess.BLACK):
    calc = list(board.legal_moves)[0].uci()
    if len(list(board.legal_moves)) > 1:
        for t in ["MEDIUM","LOW"]:
            try:
                move = Gemini.Call_Chess(board.fen(),think=t)
                board.push_uci(move)
                board.pop()
                calc = move
                break
            except:
                pass
    board.push_uci(calc)

while not board.is_game_over():
    print(f"{board}\n\nLegal Moves: {str(board.legal_moves).split('(')[1].split(')')[0]}\nType \"pgn\" to end game early\n")
    playerMove = input("Your Move -> ")
    if playerMove == "pgn":
        break
    while True:
        try:
            board.push_san(playerMove)
            break
        except:
            playerMove = input("Error! Your Move -> ")
    if not board.is_game_over():
        calc = list(board.legal_moves)[0].uci()
        if len(list(board.legal_moves)) > 1:
            for t in ["MEDIUM","LOW"]:
                try:
                    move = Gemini.Call_Chess(board.fen(),think=t)
                    board.push_uci(move)
                    board.pop()
                    calc = move
                    break
                except:
                    pass
        board.push_uci(calc)



# << IT PLAYS ITSELF >>
while not board.is_game_over():
    calc = list(board.legal_moves)[0].uci()
    if len(list(board.legal_moves)) > 1:
        for t in ["MEDIUM","LOW"]:
            try:
                move = Gemini.Call_Chess(board.fen(),think=t)
                board.push_uci(move)
                board.pop()
                calc = move
                break
            except:
                pass
    board.push_uci(calc)



print(f"---------------\n\n{board}")
print(str(chess.pgn.Game.from_board(board)))
print("\n---------------")