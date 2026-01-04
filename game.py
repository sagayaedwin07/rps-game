"""
Rock – Paper – Scissors – Plus
AI Referee Game (Best of 3)

Rules:
- Moves: rock, paper, scissors, bomb
- Bomb can be used only once
- Bomb beats all moves
- Bomb vs bomb = draw
- Invalid input does not count as a round
"""

import random

# ----------------------------
# GAME STATE
# ----------------------------
game_state = {
    "round": 1,
    "user_score": 0,
    "bot_score": 0,
    "bomb_used": False
}

# ----------------------------
# TOOL 1: Validate user move
# ----------------------------
def validate_move(move, state):
    valid_moves = ["rock", "paper", "scissors", "bomb"]

    if move not in valid_moves:
        return False

    if move == "bomb" and state["bomb_used"]:
        return False

    return True


# ----------------------------
# TOOL 2: Decide round winner
# ----------------------------
def decide_winner(user_move, bot_move):
    if user_move == bot_move:
        return "draw"

    if user_move == "bomb":
        return "user"
    if bot_move == "bomb":
        return "bot"

    rules = {
        "rock": "scissors",
        "scissors": "paper",
        "paper": "rock"
    }

    if rules[user_move] == bot_move:
        return "user"
    else:
        return "bot"


# ----------------------------
# TOOL 3: Update game state
# ----------------------------
def update_state(winner, user_move, state):
    if winner == "user":
        state["user_score"] += 1
    elif winner == "bot":
        state["bot_score"] += 1

    if user_move == "bomb":
        state["bomb_used"] = True

    state["round"] += 1


# ----------------------------
# Bot move logic
# ----------------------------
def bot_move():
    return random.choice(["rock", "paper", "scissors"])


# ----------------------------
# MAIN GAME LOOP (Best of 3)
# ----------------------------
print("Welcome to Rock Paper Scissors Plus")
print("You can use 'bomb' only once.\n")

while game_state["round"] <= 3:
    print(f"Round {game_state['round']}")
    user_move = input("Enter rock / paper / scissors / bomb: ").lower()

    if not validate_move(user_move, game_state):
        print("Invalid move. Try again.\n")
        continue

    bot_choice = bot_move()
    winner = decide_winner(user_move, bot_choice)
    update_state(winner, user_move, game_state)

    print(f"Bot chose: {bot_choice}")

    if winner == "draw":
        print("Round result: Draw")
    elif winner == "user":
        print("Round result: You win this round")
    else:
        print("Round result: Bot wins this round")

    print(f"Score -> You: {game_state['user_score']} | Bot: {game_state['bot_score']}\n")


# ----------------------------
# FINAL RESULT
# ----------------------------
print("Game Over")

if game_state["user_score"] > game_state["bot_score"]:
    print("You win the game!")
elif game_state["user_score"] < game_state["bot_score"]:
    print("Bot wins the game!")
else:
    print("The game is a draw!")
