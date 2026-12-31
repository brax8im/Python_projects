import random

lowest_num = 1
highest_num = 100

answer = random.randint(lowest_num, highest_num)
guesses = 0
is_running = True


print("WELLCOME TO *GUESS THE NUMBER*")
print(f"Please enter a number between {lowest_num} and {highest_num}")


while True:
    guess = input("Enter your guess: ")

    if guess.isdigit():
        guess = int(guess)
        guesses += 1


        if highest_num < guess or guess < lowest_num:
            print(f"please enter a number between {lowest_num} and {highest_num}")
        else:
            if guess > answer:
                print("Too high! try a lower number")
            elif guess < answer:
                print("Too low! try a higher number")
            else:
                print("CONGRATS! you got the number")
                print(f"It took you {guesses} guesses to get it")
                is_running = False
    else:
        print("Not valid!")
        print(f"please enter a number between {lowest_num} and {highest_num}")