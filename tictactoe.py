import math

board = [" "] * 9
player_score = 0
ai_score = 0

def display():
    print()
    print(f" {board[0]} | {board[1]} | {board[2]}")
    print("---+---+---")
    print(f" {board[3]} | {board[4]} | {board[5]}")
    print("---+---+---")
    print(f" {board[6]} | {board[7]} | {board[8]}")
    print()

def winner(symbol):
    wins = [
        [0,1,2],[3,4,5],[6,7,8],
        [0,3,6],[1,4,7],[2,5,8],
        [0,4,8],[2,4,6]
    ]

    for line in wins:
        if all(board[i] == symbol for i in line):
            return True
    return False

def draw():
    return " " not in board

def moves():
    return [i for i in range(9) if board[i] == " "]

def minimax(ai_turn):

    if winner("O"):
        return 1

    if winner("X"):
        return -1

    if draw():
        return 0

    if ai_turn:
        best = -math.inf

        for move in moves():
            board[move] = "O"
            score = minimax(False)
            board[move] = " "
            best = max(best, score)

        return best

    else:
        best = math.inf

        for move in moves():
            board[move] = "X"
            score = minimax(True)
            board[move] = " "
            best = min(best, score)

        return best

def ai_move():

    best_score = -math.inf
    best_move = None

    for move in moves():

        board[move] = "O"
        score = minimax(False)
        board[move] = " "

        if score > best_score:
            best_score = score
            best_move = move

    board[best_move] = "O"

def player_move():

    while True:

        try:
            pos = int(input("Choose position (1-9): ")) - 1

            if pos in range(9) and board[pos] == " ":
                board[pos] = "X"
                break

            print("Invalid move!")

        except:
            print("Enter a number only.")

print("🎮 TIC TAC TOE AI")
name = input("Enter your name: ")

print("\nPositions:")
print("1 | 2 | 3")
print("4 | 5 | 6")
print("7 | 8 | 9\n")

while True:

    board = [" "] * 9

    while True:

        display()
        print(f"{name}'s Turn (X)")
        player_move()

        if winner("X"):
            display()
            print(f"🎉 {name} Wins!")
            player_score += 1
            break

        if draw():
            display()
            print("🤝 Draw Match")
            break

        print("🤖 AI Thinking...")
        ai_move()

        if winner("O"):
            display()
            print("🤖 AI Wins!")
            ai_score += 1
            break

        if draw():
            display()
            print("🤝 Draw Match")
            break

    print("\n📊 Scoreboard")
    print(f"{name}: {player_score}")
    print(f"AI: {ai_score}")

    again = input("\nPlay again? (y/n): ").lower()

    if again != "y":
        print("Thanks for playing!")
        break