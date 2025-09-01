import random


def readRandomWord():
    f = open('workfile', 'r', encoding="utf-8")
    read_data = f.read().split()
    print(read_data)
    f.close()
    random_count = random.randint(0, len(read_data) - 1)
    return read_data[random_count].lower()


def takeStelsWord(entering_letters, word):
    result = ''
    for letter in word:
        if letter in entering_letters:
            result += letter
        else:
            result += '$'
    return result


def getLifesCount():
    while True:
        lifes_count = input("How many lifes do you have? ")
        if lifes_count.isdigit():
            break
        else:
            print("Please enter a number.")
    return lifes_count


def letsGame(lifes_count, win_word):
    lifes_count = int(lifes_count)
    entering_letters = set('')
    set_win_word = set(win_word)
    while True:
        stels_word = takeStelsWord(entering_letters, win_word)
        if stels_word == win_word:
            return True
        print("Here is your life count:")
        print(lifes_count)
        print("Here is your word:")
        print(stels_word)
        print("Here is your letters:")
        print(entering_letters)

        entering_letter = input("Enter a letter: ").lower()
        entering_letters.add(entering_letter)

        if entering_letter not in set_win_word:
            lifes_count -= 1

        if lifes_count == 0:
            return False
