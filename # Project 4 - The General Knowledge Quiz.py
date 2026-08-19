# Project 4 - The General Knowledge Quiz
# Python Programming - Industrial Training Kit
# DecodeLabs

# simple quiz game
# rules: 3 questions, +1 point for every correct answer, score printed at the end

score = 0

print("========================================")
print("      WELCOME TO THE GK QUIZ GAME")
print("========================================")
print("Answer the following 3 questions.")
print("Don't worry about upper/lower case, just type the answer.\n")

# ---------------- Question 1 ----------------
q1 = input("Q1. What is the largest ocean on Earth?")
q1 = q1.strip().lower()   # sanitizing input so extra spaces/caps dont mess things up

if q1 == "pacific":
    print("Correct!\n")
    score = score + 1
else:
    print("Wrong! The correct answer was pacific.\n")

# ---------------- Question 2 ----------------
q2 = input("Q2. How many legs do spiders have ?  ")
q2 = q2.strip().lower()

if q2 == "8":
    print("Correct!\n")
    score += 1
else:
    print("Wrong! The correct answer was 8 .\n")

# ---------------- Question 3 ----------------
q3 = input("Q3. What is the currency of Japan? ")
q3 = q3.strip().lower()

if q3 == "yen":
    print("Correct!\n")
    score += 1
else:
    print("Wrong! The correct answer was yen.\n")

# ---------------- Final Result ----------------
print("========================================")
print("Quiz over!")
print("Your final score is:", score, "/ 3")

if score == 3:
    print("Perfect score! You know your stuff.")
elif score == 2:
    print("Good job, pretty solid.")
elif score == 1:
    print("Not bad, but you can do better.")
else:
    print("Better luck next time!")