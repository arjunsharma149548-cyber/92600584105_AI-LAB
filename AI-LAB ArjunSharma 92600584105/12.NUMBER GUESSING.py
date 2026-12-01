# RollNo : 92600584105
# Name   : Arjun Sharma
 
print('========================================================')
print('             NUMBER GUESSING SYSTEM                     ')
print('========================================================')

# 1. Initialize variables OUTSIDE the loop
l = 1
h = 100

print("Think of a number between 1 and 100.")
print("Respond with 'h' for Higher, 'l' for Lower, or 'c' for Correct.\n")

while True:
    # Calculate the mid-point (integer division)
    g = (l + h) // 2
    print(f'System Guess: {g}')

    user = input('you: ').lower()

    if 'h' in user:
        # User's target number is HIGHER than the system's guess
        l = g + 1
    elif 'l' in user:
        # User's target number is LOWER than the system's guess
        h = g - 1
    elif 'c' in user:
        # User confirms correct guess
        print('Correct number:', g)
        break  # Exit the loop
    else:
        print("Invalid input! Please enter 'h', 'l', or 'c'.")

    # Guard against impossible range if user gives contradictory hints
    if l > h:
        print("Wait, your hints contradict each other! Restarting...")