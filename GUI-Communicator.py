import importlib
import chess
import sys
import importlib
Gemini = importlib.import_module("Gemini-API-Caller")

def uci_loop():
    board = chess.Board()

    while True:
        line = sys.stdin.readline()
        if not line:
            break

        line = line.strip()
        if not line:
            continue

        tokens = line.split()
        cmd = tokens[0]

        if cmd == "uci":
            print("id name Heisenberg")
            print("id author Simon Nitoi")
            print("uciok")
            sys.stdout.flush()

        elif cmd == "isready":
            print("readyok")
            sys.stdout.flush()

        elif cmd == "ucinewgame":
            board.reset()

        elif cmd == "position":
            if "startpos" in line:
                board.reset()
                if "moves" in line:
                    moves_str = line.split("moves ")[1]
                    for move_uci in moves_str.split():
                        board.push_uci(move_uci)
            elif "fen" in line:
                fen_part = line.split("fen ")[1]
                if "moves" in fen_part:
                    fen, moves_str = fen_part.split(" moves ")
                    board.set_fen(fen)
                    for move_uci in moves_str.split():
                        board.push_uci(move_uci)
                else:
                    board.set_fen(fen_part)

        elif cmd == "go":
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

            print(f"bestmove {calc}")
            sys.stdout.flush()

        elif cmd == "quit":
            break

if __name__ == "__main__":
    uci_loop()