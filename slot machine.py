import random
import time


def spin_row():
    row = ['🍋', '🍄', '🍒', '🍉', '🍇', '🍬']
    result = [random.choice(row) for _ in range(3)]
    return result


def print_row(result):
    print("*************")
    print(" | ".join(result))
    print("*************")

def get_payout(result, bet):
    if result[0] == result[1] == result[2]:
        if result[0] == '🍋':
            return bet * 2
        elif result[0] == '🍄':
            return bet * 3
        elif result[0] == '🍒':
            return bet * 4
        elif result[0] == '🍉':
            return bet * 5
        elif result[0] == '🍇':
            return bet * 10
        elif result[0] == '🍬':
            return bet * 20
    return 0



def main():
    balance = 120
    print("******************************")
    print("   Welcome to python slots    ")
    print("Symbols: 🍬 🍇 🍉 🍋 🍒 🍄")


    while balance > 0:
        print("----------------------------")
        print(f"Your balance is: ${balance}")
        print("****************************")
        bet = input("Enter your bet: $")


        if not bet.isdigit():
            print("Enter a valid bet!")
            continue

        bet = int(bet)

        if bet <= 0:
            print("Enter a valid bet!")
            continue

        if bet > balance:
            print("Insufficient funds!")
            continue

        balance -= bet
        result = spin_row()
        print("Spinning...\n")
        time.sleep(0.4)
        print_row(result)

        payout = get_payout(result, bet)

        if payout > 0:
            print(f"You won {payout}")
            balance += payout
        else:
            print("Sorry you lost!")

        play_again = input("Do you want to spin again? (Y/N): ").upper()

        if play_again != 'Y':
            print("Thank you for playing!")
            break
    print("*****************************************")
    print("Game Over! your final balance is $" + str(balance))
    print("*****************************************")








if __name__ == '__main__':
    main()