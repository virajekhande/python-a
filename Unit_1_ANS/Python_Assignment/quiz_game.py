print("=========================================")
print("   WELCOME TO THE PYTHON PIONEER QUIZ!")
print("=========================================")
print("Answer each multiple-choice question by typing A, B, C, or D.")
print("Let's see how much you know about Python!\n")


player_name = input("Please enter your name: ")
print("\nGood luck, " + player_name + "! Let's begin the quiz.\n")


questions = [
    [
        "1. Who created the Python programming language?",
        "A. James Gosling",
        "B. Guido van Rossum",
        "C. Dennis Ritchie",
        "D. Bjarne Stroustrup",
        "B"
    ],
    [
        "2. In which year was Python first released?",
        "A. 1989",
        "B. 1991",
        "C. 2000",
        "D. 1995",
        "B"
    ],
    [
        "3. Python's name was inspired by which of these?",
        "A. The snake species Python",
        "B. Monty Python's Flying Circus",
        "C. A Greek myth",
        "D. A NASA project",
        "B"
    ],
    [
        "4. Which of these is a key feature of Python?",
        "A. It is easy to read and write",
        "B. It only runs on Windows",
        "C. It cannot use libraries",
        "D. It is a compiled-only language",
        "A"
    ],
    [
        "5. Which function is used to display output in Python?",
        "A. input()",
        "B. echo()",
        "C. print()",
        "D. display()",
        "C"
    ],
    [
        "6. Which of these is used to get text input from the user?",
        "A. input()",
        "B. get()",
        "C. read()",
        "D. scan()",
        "A"
    ],
    [
        "7. What symbol does Python use to start a comment?",
        "A. //",
        "B. #",
        "C. /*",
        "D. --",
        "B"
    ],
]


score = 0


play_again = "yes"

while play_again == "yes":

    
    score = 0

    
    for q in questions:
        question_text = q[0]
        option_a = q[1]
        option_b = q[2]
        option_c = q[3]
        option_d = q[4]
        correct_answer = q[5]

    
        print(question_text)
        print(option_a)
        print(option_b)
        print(option_c)
        print(option_d)

     
        user_answer = input("Your answer: ").strip().upper()

      
        if user_answer == correct_answer:
            print("Correct!\n")
            # Use += to increment the score
            score += 1
        else:
            print("Incorrect. The right answer was " + correct_answer + ".\n")

   
    total_questions = len(questions)
    print("=========================================")
    print(player_name + ", you scored " + str(score) + " out of " + str(total_questions) + "!")

  
    if score == total_questions:
        print("Excellent job! You are a true Python Pioneer!")
    elif score >= total_questions / 2:
        print("Good effort! You know your Python basics well.")
    else:
        print("You need more practice. Keep learning Python!")

    print("=========================================\n")
    play_again = input("Would you like to play again? (yes/no): ").strip().lower()

    if play_again == "yes":
        print("\nGreat! Restarting the quiz...\n")
    else:
        print("\nThanks for playing the Python Pioneer Quiz, " + player_name + "! Goodbye!")
