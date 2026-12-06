import random

def play_game():

    choices = ["rock", "paper", "scissors"]

    user_score = 0
    computer_score = 0

    while True:

        user_choice = input("\nChoose rock, paper, scissors (or exit): ").lower()

        if user_choice == "exit":
            break

        if user_choice not in choices:
            print("Invalid choice! Try again.")
            continue

        computer_choice = random.choice(choices)

        print("You chose:", user_choice)
        print("Computer chose:", computer_choice)

        if user_choice == computer_choice:
            print("It's a Draw!")

        elif (
            (user_choice == "rock" and computer_choice == "scissors") or
            (user_choice == "paper" and computer_choice == "rock") or
            (user_choice == "scissors" and computer_choice == "paper")
        ):
            print("You Win!")
            user_score += 1

        else:
            print("Computer Wins!")
            computer_score += 1

        print("Your Score:", user_score)
        print("Computer Score:", computer_score)

    print("\nFinal Score:")
    print("You:", user_score)
    print("Computer:", computer_score)


play_game()


def show_balance(balance):
    print("Your balance is:", balance)


def deposit(balance):
    amount = float(input("Enter deposit amount: "))

    if amount > 0:
        balance += amount
        print("Depost succesfull")
    else:
        print("Invalid amount!")

    return balance


def withdraw(balance):
    amount = float(input("Enter withdraw amount: "))

    if amount <= 0:
        print("Invalid amount!")

    elif amount > balance:
        print(" balance is not enough!")

    else:
        balance -= amount
        print("Withdraw successful!")

    return balance


balance = 1000

while True:

    print("\n===== ATM MENU =====")
    print("1. Check Balance")
    print("2. Deposit")
    print("3. Withdraw")
    print("4. Exit")

    choice = input("Choose an option: ")

    if choice == "1":
        show_balance(balance)

    elif choice == "2":
        balance = deposit(balance)

    elif choice == "3":
        balance = withdraw(balance)

    elif choice == "4":
        print("Thank you for using ATM!")
        break

    else:
        print("Invalid choice! Try again.")



# def start_quiz():

#     questions = [
#         "What is the capital of Egypt?",
#         "How many days are in a week?",
#         "What is 5 + 5?"
#     ]

#     answers = [
#         "cairo",
#         "7",
#         "10"
#     ]

#     score = 0

#     for i in range(len(questions)):

#         print("\nQuestion:", questions[i])

#         user_answer = input("Your answer: ")

#         if user_answer.lower().strip() == answers[i]:
#             print("Correct!")
#             score += 1
#         else: 
#             print("Wrong!")

#     print("\nYour final score:", score, "/", len(questions))


# start_quiz()        