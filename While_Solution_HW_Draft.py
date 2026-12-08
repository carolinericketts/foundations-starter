# Example solution: While Loop
import random
options = ["Rock", "Paper", "Scissors"]

#DO NOT MODIFY ABOVE THIS LINE:
#_______________________________________

def game():
    #OBJECTIVE ONE: Design a rock, paper, scissors game intended to go for three rounds.
    #OBJECTIVE TWO: Modify your loop to go for three rounds OR stop when one player has reached two points.
    """Input your docstring here (to be added in final solution)."""
    user_score = 0
    comp_score = 0
    round = 0
    while round < 3:
        user = input("Rock, Paper, or Scissors?: ")
        comp = random.choice(options)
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
    """Input your docstring here (to be added in final solution)."""
    while True:
        user_input = input("Wanna play best of three Rock, Paper, Scissors? Y/N: ")
        if user_input == "Y":
            game()
        elif user_input == "N":
            break
            
        

if __name__ == "__main__":
    main()
    
    
            
    
    
