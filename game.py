from project.hangman import getLifesCount, letsGame, readRandomWord

word = readRandomWord()
while True:
    can_see = input("Would you like to see the word for debug? Yes/No: ")

    if can_see.lower() == "yes":
        can_see = True
        break
    elif can_see.lower() == "no":
        can_see = False
        break

if can_see:
    print("The word was: " + word)

lifes_count = getLifesCount()
is_winning = letsGame(lifes_count, word)
if is_winning:
    print('You won!')
else:
    print('You lost!')
