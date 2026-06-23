# TASK 1
#     GUESS THE NUMBER

import selenium
import random

#generate random number
gnum=random.randint(1,10)
#print(gnum)

#user guesses the generated number
while True:
    user_guess=int(input("Enter your guess within numbers 1 to 10: ")) # Get guess from the user

    # Checking guessed number is correct or not
    if user_guess<gnum:
        print("Too low")
    elif user_guess>gnum:
        print("Too high")
    elif user_guess==gnum:
          print("You guessed correctly")
          print ("Random number:",gnum)
          print ("Guessed number:",user_guess)
          break



#      WORD SCRAMBLE
#creating a list contains words
words=('java','python','csharp')

# select a random word from this list
original=random.choice(words)

select_list=list(original) #convert chosen word into list of alphabets
random.shuffle(select_list)#shuffle the selected word list
scrambled_word=''.join(select_list) #join the scrambled word list elements into a word

attempts=0
while attempts<5: # Give user 5 attempts to try
    print("Scrambled word:",scrambled_word)
    guessed_word=input("Guess the correct word of the scrambled word:")# get guess from the user
    # compare guessed and original words
    if guessed_word==original:
        print("Correct Guess")
        print("Scrambled word:",scrambled_word)
        print("Correct word:",original)
        print("Guessed word:",guessed_word)
        break
    else:
        print("Incorrect Guess")
attempts+=1




