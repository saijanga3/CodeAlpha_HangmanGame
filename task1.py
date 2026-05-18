import random
print("----------Guessing Game----------")

words = ["apple","tiger","chair","school","india"]
word = random.choice(words)

print("word:","_"*len(word))

chance = 6
guessed_letters = ""

while chance > 0:
    guess = input("Enter a letter: ").lower()
    if guess in word:
        print("Correct!")
        guessed_letters += guess
    else:
        chance -= 1
        print("Wrong!")
        print("Remaining chances :",chance)
    display =""
    for letter in word:
        if letter in guessed_letters:
            display += letter
        else:
            display += "_"
    print("Word:",display)

    if '_' not in display:
        print("========You Won!========")
        break
if '_' in display:
    print("========YOU LOST!========")
    print("The Word was",word)
