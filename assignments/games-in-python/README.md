
# 📘 Assignment: Hangman Game

## 🎯 Objective

Practice Python strings, loops, conditionals, and user input by building a classic Hangman word-guessing game.

## 📝 Tasks

### 🛠️ Set Up the Game

#### Description
Create the initial game state using the starter code and a predefined list of words.

#### Requirements
Completed program should:

- Randomly select a secret word from the provided word list
- Track guessed letters and the number of incorrect guesses
- Set a maximum number of incorrect guesses
- Display the secret word as underscores for unguessed letters

### 🛠️ Implement the Game Loop

#### Description
Use a loop to accept player guesses and update the game until the player wins or loses.

#### Requirements
Completed program should:

- Prompt the player to enter one letter per guess
- Reveal correctly guessed letters in the current progress display
- Decrease the remaining incorrect guesses after an incorrect guess
- End when the word is completely guessed or the attempts are exhausted
- Display a clear win or lose message
