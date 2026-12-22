# Example solution: For Loop
import random
options = ["Rock", "Paper", "Scissors"]

#DO NOT MODIFY ABOVE THIS LINE:
#_______________________________________

def game():
    #OBJECTIVE ONE: Design a rock, paper, scissors game intended to go for three rounds.
    #OBJECTIVE TWO: Modify your loop to go for three rounds OR stop when one player has reached two points.
    """best of three rock, paper, scissors game which tracks and prints rounds and points, and prints the final outcome

Takes in a string input from the user as user.
If user beats comp, prints "I chose {comp}. You win this round!" and updates user_score by 1.
If comp beats user, prints "I chose {comp}. You lose this round!" and updates comp_score by 1.
If user equals comp, prints "I chose {comp}. Draw!"
Prints "Your score: {user_score}; My score: {comp_score}" for each round, updating round by 1.
If user reaches two points first or has a higher score in the third round, prints "You won the game!" and exits loop.
If comp reaches two points first or has a higher score in the third round, prints "You lost the game!" and exits loop.
If user and comp points are equal after the third round, prints "Draw!" and exits loop.

    PARAMS:
        - user: string"""
    
    # defining variables
    user_score = 0
    comp_score = 0
    round = 0
    for round in range(3):
        user = input("Rock, Paper, or Scissors?: ")
        comp = random.choice(options)
        # generating computer responses per round
        if user == comp:
            print(f"I chose {comp}. Draw!")
        elif (user == "Rock" and comp == "Scissors") or (user == "Paper" and comp == "Rock") or (user == "Scissors" and comp == "Paper"):
            print(f"I chose {comp}. You win this round!")
            user_score += 1
        elif (user == "Scissors" and comp == "Rock") or (user == "Rock" and comp == "Paper") or (user == "Paper" and comp == "Scissors"):
            print(f"I chose {comp}. You lose this round!")
            comp_score += 1
        print(f"Your score: {user_score}; My score: {comp_score}")
        round += 1
        # updating round
        if (user_score >= 2 and comp_score != 2) or (user_score > comp_score and round == 3):
            print("You won the game!")
            break
        elif (comp_score >= 2 and user_score != 2) or (user_score < comp_score and round == 3):
            print("You lost the game!")
            break
        elif (user_score == comp_score and round == 3):
            print("Draw!")
            break
        else:
            continue

def main():
    #OBJECTIVE THREE: Create a loop that asks the user if they would like to play a best of three game of Rock, Paper Scissors. If they do, direct them to the game.
    """asks user if they want to play a best of three rock, paper, scissors game, directs them accordingly

Takes in a string input from the user as user_input.
If user enters Y, directs them to game().
If user enters N, exits loop.

    PARAMS:
        - user_input: string"""
    
    while True:
        user_input = input("Wanna play best of three Rock, Paper, Scissors? Y/N: ")
        # directing user to game
        if user_input == "Y":
            game()
        # exiting loop
        elif user_input == "N":
            break

if __name__ == "__main__":
    main()       
