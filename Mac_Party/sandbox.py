print(f"Welcome to Mac Party x! ")
print(f"Your current point total is x points! ")
choice = input(f"Select the game you want to play x:\n1. Look Away\n2. Slot Machine\n3. Pig\n Input game number here: ")
game_start = True

while game_start:
    
    if choice == "1":
        first_move = int(input("Enter your first move: "))
        if first_move < 1 or first_move > 4:
            print("\n****Invalid input, try again****\n")
            continue
        
        second_move = int(input("Enter your second move: "))
        if second_move < 1 or second_move > 4:
            print("\n****Invalid input, try again****\n")
            continue
        
        third_move = int(input("Enter your third move: "))
        if third_move < 1 or third_move > 4:
            print("\n****Invalid input, try again****\n")
            continue
        
        game_start = False
        

print("\n*****************ROUND 1*****************")
print(f"You looked in the {first_move} direction")
print(f"CPU1 looked in the {cpu1_move} direction")
print(f"CPU2 looked in the {cpu2_move} direction")
print("******************************************\n")