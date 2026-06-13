import random
import time

def welcome():
    print("===================================")
    print("Interview Simulator")
    print("===================================")
    name = input("Enter your name: ")
    return name


def choose_career():
    print("\nChoose a career:")
    print("1. Finance Analyst")
    print("2. Marketing Manager")
    print("3. Software Developer")
    print("4. Customer Service")

    choice = input("Enter your choice: ")

    if choice == "1":
        return "Finance Analyst"
    elif choice == "2":
        return "Marketing Manager"
    elif choice == "3":
        return "Software Developer"
    elif choice == "4":
        return "Customer Service"
    else:
        print("Invalid choice. Finance Analyst selected.")
        return "Finance Analyst"


def choose_difficulty():
    print("\nChoose difficulty:")
    print("1. Easy")
    print("2. Medium")
    print("3. Hard")

    choice = input("Enter your choice: ")

    if choice == "1":
        return "Easy"
    elif choice == "2":
        return "Medium"
    elif choice == "3":
        return "Hard"
    else:
        print("Invalid choice. Easy selected.")
        return "Easy"


def get_questions(career, difficulty):
    questions = {
        "Finance Analyst": {
            "Easy": [
                "Tell me about yourself.",
                "Why are you interested in finance?",
                "What are your strengths?"
            ],
            "Medium": [
                "Describe a time you worked with numbers or data.",
                "How would you handle a mistake in a financial report?",
                "How do you manage deadlines?"
            ],
            "Hard": [
                "Explain one financial ratio and why it is useful.",
                "How would rising interest rates affect a company?",
                "How would you analyze if a company is financially healthy?"
            ]
        },

        "Marketing Manager": {
            "Easy": [
                "Tell me about yourself.",
                "Why are you interested in marketing?",
                "What makes a good advertisement?"
            ],
            "Medium": [
                "How would you promote a new product?",
                "Describe a creative idea you had.",
                "How do you understand customer needs?"
            ],
            "Hard": [
                "How would you create a marketing strategy for a new brand?",
                "How would you measure if a campaign was successful?",
                "How would you handle negative customer feedback online?"
            ]
        },

        "Software Developer": {
            "Easy": [
                "Tell me about yourself.",
                "Why do you like coding?",
                "What programming language do you enjoy and why?"
            ],
            "Medium": [
                "Describe a project you built.",
                "How do you solve difficult coding problems?",
                "How do you debug your code?"
            ],
            "Hard": [
                "Explain how you would design a simple app from start to finish.",
                "How would you improve the performance of a slow program?",
                "Describe a time you had to learn a new technology quickly."
            ]
        },

        "Customer Service": {
            "Easy": [
                "Tell me about yourself.",
                "Why do you want to work in customer service?",
                "What does good customer service mean to you?"
            ],
            "Medium": [
                "How would you handle an angry customer?",
                "Describe a time you helped someone.",
                "How do you stay calm under pressure?"
            ],
            "Hard": [
                "How would you handle a customer who refuses every solution?",
                "How would you deal with a long line and frustrated customers?",
                "Describe how you would turn a negative customer experience into a positive one."
            ]
        }
    }

    return questions[career][difficulty]


def score_answer(answer, response_time):
    score = 0
    answer = answer.lower()

    keywords = [
        "experience", "team", "learn", "skills", "goal",
        "communication", "problem", "responsible", "leadership",
        "data", "customer", "project", "improve", "organized",
        "analyze", "strategy", "solution", "challenge"
    ]

    for word in keywords:
        if word in answer:
            score += 1

    if len(answer) > 100:
        score += 2
    elif len(answer) > 50:
        score += 1

    if response_time < 30:
        score += 1

    if score > 10:
        score = 10

    return score


def give_feedback(score):
    if score >= 8:
        return "Excellent answer! You gave a strong and detailed response."
    elif score >= 5:
        return "Good answer, but you can add more specific examples."
    else:
        return "Try to give more details, examples, and relevant skills."


def candidate_profile(final_score):
    if final_score >= 85:
        return "Outstanding Candidate"
    elif final_score >= 70:
        return "Strong Candidate"
    elif final_score >= 50:
        return "Developing Candidate"
    else:
        return "Needs More Practice"


def run_interview(name, career, difficulty):
    questions = get_questions(career, difficulty)
    selected_questions = random.sample(questions, 3)

    total_score = 0

    print("\nStarting interview...")
    print("Career:", career)
    print("Difficulty:", difficulty)

    for i in range(len(selected_questions)):
        print("\nQuestion", i + 1)
        print(selected_questions[i])

        start = time.time()
        answer = input("Your answer: ")
        end = time.time()

        response_time = round(end - start)

        score = score_answer(answer, response_time)
        feedback = give_feedback(score)

        total_score += score

        print("Response time:", response_time, "seconds")
        print("Score:", score, "/10")
        print("Feedback:", feedback)

    final_score = round((total_score / 30) * 100)
    profile = candidate_profile(final_score)

    print("\n===================================")
    print("          INTERVIEW REPORT")
    print("===================================")
    print("Candidate:", name)
    print("Career:", career)
    print("Difficulty:", difficulty)
    print("Final Score:", final_score, "%")
    print("Candidate Profile:", profile)

    if final_score >= 80:
        print("Result: You are ready for this interview!")
    elif final_score >= 60:
        print("Result: Good job, but keep practicing.")
    else:
        print("Result: You need more practice before the interview.")

    print("===================================")

    with open("interview_results.txt", "a") as file:
        file.write(name + " - " + career + " - " + difficulty + " - " + str(final_score) + "%\n")


def main():
    name = welcome()
    career = choose_career()
    difficulty = choose_difficulty()
    run_interview(name, career, difficulty)


main()