from random import randint
from time import sleep


def look_away(first_move, second_move, third_move):
    """
    Simulates the MacParty Look Away game for three rounds.
    
    Receives:
        first_move (int): The player's move for round 1 (1=up, 2=down, 3=left, 4=right).
        second_move (int): The player's move for round 2.
        third_move (int): The player's move for round 3.
        
    And returns Total points earned (10 points for each round won).
    """
    score = 0
    round_num = 0

    # Play 3 rounds of the game
    while round_num < 3:
        round_num += 1
        cpu1_move = randint(1, 4)
        cpu2_move = randint(1, 4)

        # Assign player's move for the current round
        if round_num == 1:
            player_move = first_move
        elif round_num == 2:
            player_move = second_move
        else:
            player_move = third_move

        # Player wins if their move is different from both computers
        if player_move != cpu1_move and player_move != cpu2_move:
            result = "YOU WIN!"
            score += 10
        else:
            result = "YOU LOSE!"

        print(f"Round {round_num}: CPU1 = {cpu1_move}, CPU2 = {cpu2_move}, You = {player_move} ➡️ {result}")

    return score


def num_symbol(num):
    """
    Converts a number (1-4) into a slot machine emoji symbol.
    """
    if num == 1:
        return "❤️"
    elif num == 2:
        return "🍒"
    elif num == 3:
        return "🌟"
    else:
        return "🥚"


def slot_machine(bet):
    """
    Simulates the MacParty Slot Machine game.
    Receives an integer number of points the player bets.
    Returns the the total points won (5x for 3 matches, 2x for 2 matches, 0 for none).
    """
    # Generate 3 random symbols
    slot_1 = randint(1, 4)
    slot_2 = randint(1, 4)
    slot_3 = randint(1, 4)

    # Convert numbers to emoji symbols
    symbol_1 = num_symbol(slot_1)
    symbol_2 = num_symbol(slot_2)
    symbol_3 = num_symbol(slot_3)

    # Check how many symbols match
    if slot_1 == slot_2 and slot_1 == slot_3:
        winnings = bet * 5
    elif slot_1 == slot_2 or slot_1 == slot_3 or slot_2 == slot_3:
        winnings = bet * 2
    else:
        winnings = 0

    print(f"{symbol_1}|{symbol_2}|{symbol_3} ➡️ You win {winnings} points")
    return winnings


def pig_dice(threshold):
    """
    Simulates the MacParty Pig Dice game. Receives the target score the player must exceed.
    Returns points won, 0 for a normal loss, or -1 for catastrophic loss.
    """
    total = 0
    i = 0
    result = 0
    status = True
    roll_track = " Rolls:"

    # Keep rolling until a win/loss condition is met
    while status:
        i += 1
        dice_1 = randint(1, 6)
        dice_2 = randint(1, 6)
        die_values = f" ({dice_1},{dice_2})"
        total += dice_1 + dice_2

        # Check results for special loss or win
        if dice_1 == 1 and dice_2 == 1:
            roll_track += die_values
            result = 0   # Catastrophic loss
            status = False
        elif dice_1 == 1 or dice_2 == 1:
            roll_track += die_values
            result = 1   # Normal loss
            status = False
        elif total > threshold:
            roll_track += die_values
            result = 2   # Win
            status = False
        else:
            roll_track += die_values
            continue

    # Output results in one line
    if result == 0:
        print(f"\nThreshold {threshold}.{roll_track}. Catastrophic Loss!!!")
        return -1
    elif result == 1:
        print(f"\nThreshold {threshold}.{roll_track}. Loss!")
        return 0
    elif result == 2:
        points = 30 * i # For every roll 
        print(f"\nThreshold {threshold}.{roll_track}. Win ({points} points)!!!")
        return points


def games_room(name):
    """
    Main game room function that allows the user to play multiple games,
    and loops through a few options as long as the user wants to play
    The final score is printed after the player quits.
    """
    status = True
    points = 50  # Starting score so they can bet

    while status:
        game_start = True

        print(f"\nWelcome to Mac Party {name}! ")
        print(f"Your current point total is {points} points! ")
        choice = input(f"Select the game you want to play {name}:\n1. Look Away\n2. Slot Machine\n3. Pig\n0. to exit\nInput game number here: ")

        # ---- CODE FOR LOOK AWAY GAME ----
        if choice == "1":
            while game_start:
                # Ask for player's moves and validate
                first_move = int(input("Enter your first move (1-4): "))
                if first_move < 1 or first_move > 4:
                    print("\n****Invalid input, try again****\n")
                    continue

                second_move = int(input("Enter your second move (1-4): "))
                if second_move < 1 or second_move > 4:
                    print("\n****Invalid input, try again****\n")
                    continue

                third_move = int(input("Enter your third move (1-4): "))
                if third_move < 1 or third_move > 4:
                    print("\n****Invalid input, try again****\n")
                    continue

                # Play and update points
                points_gained = look_away(first_move, second_move, third_move)
                points += points_gained
                print(points)
                game_start = False

        # ---- CODE FOR SLOT MACHINE ----
        elif choice == "2":
            betting = True
            while betting:
                bet = input("Enter an amount you want to bet: ")

                # Validate bet
                if not bet.isdigit():
                    print("\nEnter a valid betting amount that is a positive integer!\n")
                    continue
                bet = int(bet)
                if bet > points:
                    print(f"\nYour bet of {bet} points cannot be more than your {points} points!!!\n")
                    continue
                else:
                    betting = False

            # Deduct bet, play, and add winnings
            points -= bet
            points += slot_machine(bet)

        # ---- CODE FOR PIG DICE ----
        elif choice == "3":
            pig_input = True
            while pig_input:
                threshold = input("\nEnter a threshold: ")

                if not threshold.isdigit():
                    print("\nEnter a valid threshold that is a positive integer!\n")
                    continue

                threshold = int(threshold)
                pig_input = False

            # Play Pig game and apply results
            points_gained = pig_dice(threshold)
            if points_gained == -1:
                points = 0
            else:
                points += points_gained

        # ---- CODE FOR QUITTING ----
        elif choice == "0":
            print("\nBye!\nHope you had fun!\n")
            status = False

        # ---- CODE FOR INVALID CHOICES ----
        else:
            penalty = randint(1, 20)
            points = max(0, points - penalty)  # Prevent negative scores by picking zero when the penalty is greater than user points
            print(f"\nInvalid choice! You lost {penalty} points.")

    return points


def print_signature():
    """
    Asks for the user's name, starts the games room, 
    and displays their final score.
    """
    name = input("Enter your username: ")
    final_score = games_room(name)
    print(f"\n{name}, your final score was {final_score} points!")


# Start the program
print_signature()
