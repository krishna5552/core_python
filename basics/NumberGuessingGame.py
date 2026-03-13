# Rules

# Number is randomly chosen between 1 and 100 (inclusive)
# User gets unlimited guesses
# After each wrong guess, print Too high! or Too low!
# When correct, print the number of attempts taken
# Ask the user if they want to play again

import random 

#generate random number 
random_number = random.randint(1,100)

#Unlimited guess from user until user guesses correct number 

correct_flag = False
counter = 0
while not correct_flag:
    counter += 1
    guessed_number = -1
    input_val = input("Guess a number between 1 and 100: ")
    if input_val.isnumeric():
        guessed_number = int(input_val)
    else:
        print("Invalid input, enter a number")
        continue
    if guessed_number < 1 or guessed_number > 100 :
        print("Please guess between 1 and 100")
    if guessed_number == random_number:
        print("Correct! You got it in ", counter," attempts.")
        correct_flag = True
    if guessed_number < random_number:
        print("Too Low!")
    if guessed_number > random_number:
        print("Too High!")
    
    
# Issues :
"""
1) Using if instead of elif for the guesses

    Your code — all 3 ifs run independently
    if guessed_number == random_number:  # sets correct_flag = True
        ...
    if guessed_number < random_number:   # still runs! prints "Too Low!" even after correct
        ...
    if guessed_number > random_number:
        ...

    if guessed_number < 1 or guessed_number > 100:
    print("Please guess between 1 and 100")
# no `else` — code continues and hits the comparison checks with guessed_number = -1 or 0

2) If someone enters 0, it prints the range warning and also prints Too Low!. Fix with elif:

3) Counter increments even on invalid inputType abc — counter goes up. The guess didn't happen, so it shouldn't count.
Move counter += 1 to after the validation block.

4) isnumeric() doesn't handle negatives
"-5".isnumeric() returns False, so -5 is treated as invalid input instead of an out-of-range guess. Use try/except instead:

    try:
        guessed_number = int(input_val)
    except ValueError:
        print("Invalid input, enter a number")
        continue
        
5) correct_flag is unnecessary.You already have break available. A boolean flag just adds noise here:


"""

# Recommendations :

"""
1) Use f-strings — cleaner than comma-separated print:

    # yours
    print("Correct! You got it in ", counter," attempts.")

    # gold
    print(f"Correct! You got it in {counter} attempts.")

2) Wrap in a function + add play again

    def play():
        random_number = random.randint(1, 100)
        counter = 0
        while True:
        ...

    while True:
        play()
        again = input("Play again? (yes/no): ").strip().lower()
        if again != "yes":
            print("Thanks for playing!")
            break
"""
