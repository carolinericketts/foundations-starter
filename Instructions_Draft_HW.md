# Homework: Loops

# Learning Outcomes
You will complete two loops, one in each function, to create a functional looping set of three-round rock, paper, scissors games.

For this homework, you need to complete three tasks:

  1. Within `game()`, create a loop utilizing the `random()` function to create a three-round rock, paper, scissors game.
  2. Modify your code in `game()` to track each player's score, and to stop the game at three rounds OR when one player has reached two points.
  3. Code a loop within the main function to ask if the player wants to play, which continues until the player answers no.

So you understand what we are shooting for, an example run looks like this:
```
Wanna play best of three Rock, Paper, Scissors? Y/N: Y
Rock, Paper, or Scissors?: Rock
I chose Scissors. You win this round!
Your score: 1; My score: 0
Rock, Paper, or Scissors?: Paper
I chose Scissors. You lose this round!
Your score: 1; My score: 1
Rock, Paper, or Scissors?: Scissors
I chose Rock. You lose this round!
Your score: 1; My score: 2
You lost the game!
Wanna play best of three Rock, Paper, Scissors? Y/N: Y
Rock, Paper, or Scissors?: Rock
I chose Rock. Draw!
Your score: 0; My score: 0
Rock, Paper, or Scissors?: Paper
I chose Rock. You win this round!
Your score: 1; My score: 0
Rock, Paper, or Scissors?: Scissors
I chose Scissors. Draw!
Your score: 1; My score: 0
You won the game!
Wanna play best of three Rock, Paper, Scissors? Y/N: N
```

Complete the three tasks described below. 

You need to add a docstring inside both functions you implement as well as small but informative comments explaining your logic. You do not need to do input checking.


## Task 1: Set up a three-round game of rock, paper, scissors

### Within `game()` function

The objective of this task is to create a three-round rock, paper, scissors game using a loop within the game() function with the random() function. 

  * If the user inputs a response (ex. "Rock") that beats the computer (ex. "Scissors"), then the function should print out the following message:
    `I chose Scissors. You win this round!`
  * If the user inputs a response (ex. "Paper") that loses against the computer (ex., "Scissors"), then the function should print out the following message:
    `I chose Scissors. You lose this round!`
  * If the user inputs a response that is the same as the computer (ex. "Scissors"), then the function should print out the following message:
    `I chose Scissors. Draw!`

### Tip:

The global variable `options` will be useful in the `random()` function!


## Task 2: Track points

### Within `game()` function

The objective of this task is to modify your code in `game()` to track each player's score for each game, and to stop each game at three rounds OR when one player has reached two points.

  * After printing each round's winner, the function should print out the following message, with [user's score] being the user's current score and [computer's score] being the computer's current score:
    `Your score: [user's score]; My score: [computer's score]`
  * If the user's score is greater than the computer's score after the third round, or if the user reaches a score of 2 after the second round, the game should end, and the function should print the following message:
    `You won the game!`.
  * If the user's score is less than the computer's score after the third round, or if the computer reaches a score of 2 after the second round, the game should end, and the function should print the following message:
    `You lose the game!`.
  * If the user's score is equal to the computer's score after the third round, the game should end, and the function should print the following message:
    `Draw!`.


## Task 3: Continuous Playing

### Within `main()` function

The objective of this task is to code a loop within the main function to continuously ask if the player wants to play, which continues until the player answers no.

  * If the user wants to play, direct them to the game function.
  * If the user does not want to play, exit the loop.


# Output Examples


## A: Does not want to play

```
Wanna play best of three Rock, Paper, Scissors? Y/N: N
```

## B: Wants to play one game, wins on second round

```
Wanna play best of three Rock, Paper, Scissors? Y/N: Y
Rock, Paper, or Scissors?: Rock
I chose Scissors. You win this round!
Your score: 1; My score: 0
Rock, Paper, or Scissors?: Paper
I chose Rock. You win this round!
Your score: 2; My score: 0
You won the game!
Wanna play best of three Rock, Paper, Scissors? Y/N: N
```

## C: Plays one round, draw

```
Wanna play best of three Rock, Paper, Scissors? Y/N: Y
Rock, Paper, or Scissors?: Scissors
I chose Rock. You lose this round!
Your score: 0; My score: 1
Rock, Paper, or Scissors?: Rock
I chose Scissors. You win this round!
Your score: 1; My score: 1
Rock, Paper, or Scissors?: Paper
I chose Paper. Draw!
Your score: 1; My score: 1
Draw!
Wanna play best of three Rock, Paper, Scissors? Y/N: N
```

## D: Plays two rounds, loses then a draw

```
Wanna play best of three Rock, Paper, Scissors? Y/N: Y
Rock, Paper, or Scissors?: Rock
I chose Scissors. You win this round!
Your score: 1; My score: 0
Rock, Paper, or Scissors?: Paper
I chose Scissors. You lose this round!
Your score: 1; My score: 1
Rock, Paper, or Scissors?: Scissors
I chose Rock. You lose this round!
Your score: 1; My score: 2
You lost the game!
Wanna play best of three Rock, Paper, Scissors? Y/N: Y
Rock, Paper, or Scissors?: Rock
I chose Rock. Draw!
Your score: 0; My score: 0
Rock, Paper, or Scissors?: Paper
I chose Rock. You win this round!
Your score: 1; My score: 0
Rock, Paper, or Scissors?: Scissors
I chose Rock. You lose this round!
Your score: 1; My score: 1
Draw!
Wanna play best of three Rock, Paper, Scissors? Y/N: N
```
