import random

def dice_simulator():
    print("🎲 Welcome to the Dice Rolling Simulator! 🎲")

    # Start the main loop to keep the game running
    while True:
        # Get the user's input to roll the dice
        command = input("\nPress [R] to roll the dice or [Q] to quit: ").strip().lower()

        if command == 'q':
            print("\nThanks for playing! See you next time.")
            break # Exit the while loop

        elif command == 'r':
            print("\nRolling the dice...")
            
            # Use random.randint to simulate two standard six-sided dice
            die1 = random.randint(1, 6)
            die2 = random.randint(1, 6)
            
            total = die1 + die2

            # Display the results
            print(f"Die 1: **{die1}**")
            print(f"Die 2: **{die2}**")
            print(f"Total: **{total}**")

            # Add a simple fun message based on the roll (using conditional logic)
            if total == 7:
                print("🌟 Lucky Seven!")
            elif total == 12:
                print("✨ Snake Eyes!")
            elif total == 2:
                print("🔥 Boxcars!")
            else:
                print("Good roll!")

        else:
            print("Invalid command. Please enter 'R' to roll or 'Q' to quit.")

# Start the simulator
dice_simulator()
