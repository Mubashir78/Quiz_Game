from time import sleep
from sys import stdout
from typing import List

question_count = 0


def print_slow(text: str) -> None:
    for letter in text:
        stdout.write(letter)
        stdout.flush()
        sleep(0.025)
    print(" ")


def question_maker(question: str, correct_answers: List[str]) -> None:
    global question_count
    question_count += 1
    print_slow(f"\nQuestion No. {question_count}:")
    sleep(1)
    print_slow(question)
    sleep(1.2)

    while True:
        user_answer = input("\nYour answer: ").lower()
        if isinstance(correct_answers, str):
            correct_answers = [correct_answers]
        if user_answer in correct_answers:
            print_slow("\nCorrect answer!")
            sleep(1)
            print_slow("Let's move on to the next question.")
            sleep(1)
            break
        else:
            print_slow("Wrong answer, please try again.")
            sleep(1.2)


def no_more_questions() -> None:
    print_slow("\nOops, looks like that's all for now.")
    sleep(1)
    print_slow(f"You answered {question_count} questions so far.")
    sleep(1.2)
    print_slow("\nThank you for playing!")
    sleep(0.6)
    print_slow("\nThe script will now exit.")
    sleep(1)


def main() -> None:
    print_slow("Welcome to a game under progress.")
    sleep(1)
    ready = input("Are you ready to play? (y/n): ").lower()

    if ready == "y":
        question_maker("How many colours are there in the rainbow?", ["7", "seven"])
        question_maker("What is my name?", ["mubashir ahmed"])
        question_maker("How many days are there in a year?", ["365", "three sixty five"])
        question_maker("What is the name of the highest peak/mountain?", ["everest", "mount everest"])
        question_maker("Who is called the father of computers?", ["babbage", "charles babbage"])
        no_more_questions()


if __name__ == "__main__":
    main()
