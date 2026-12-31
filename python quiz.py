questions = ("1. What is the chemical symbol for gold? ",
             "2. Which planet is known as the Red Planet? ",
             "3. What gas do plants absorb from the atmosphere during photosynthesis? ",
             "4. What is the largest organ in the human body? ",
             "5. Which force keeps the planets orbiting the Sun? ")

options = (("A. Ag", "B. Au", "C. Gd", "D. Go"),
           ("A. Venus", "B. Jupiter", "C. Mars", "D. Mercury"),
           ("A. Oxygen", "B. Nitrogen", "C. Carbon dioxide", "D. Hydrogen"),
           ("A. Heart", "B. Liver", "C. Brain", "D. Skin"),
           ("A. Magnetism", "B. Friction", "C. Gravity", "D. Electricity"))

answers = ("B", "C", "C", "D", "C")

guesses = []
question_num = 0
score = 0

for question in questions:
    print("-----------------------")
    print(question)
    for option in options[question_num]:
        print(option)
    guess = input("Choose the correct answer (A, B, C, D): ").upper()
    answer = answers[question_num]
    if guess == answer:
        print("CORRECT!")
        score += 1
    else:
        print("INCORRECT!")
        print(f"The right answer is {answer}")
    question_num += 1
    guesses.append(guess)

print("-----------------------")
print("        RESULTS        ")
print("-----------------------")

print("guesses: ", end="")
for guess in guesses:
    print(guess, end=" ")

print()
print("answers: ", end="")
for answer in answers:
    print(answer, end=" ")


print()
print("-----------------------")
score = int((score / len(answers)) * 100)
print(f"Your final score is: {score}%")