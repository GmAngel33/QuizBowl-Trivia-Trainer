import csv
import random
import os

# Load questions from a CSV file
def load_questions(filename):
    questions = []
    with open(filename, mode='r', encoding='utf-8') as file:
        sample = file.readline()
        file.seek(0)

        # Check if the first line looks like a header
        if "question" in sample.lower() or "answer" in sample.lower():
            reader = csv.DictReader(file)
            for row in reader:
                q = row.get("question") or row.get("Question") or ""
                a = row.get("answer") or row.get("Answer") or ""
                if q and a:
                    questions.append({"question": q.strip(), "answer": a.strip()})
        else:
            # No headers — just raw question, answer pairs
            reader = csv.reader(file)
            for row in reader:
                if len(row) >= 2:
                    question_text = row[0].strip()
                    answer_text = row[1].strip()
                    questions.append({"question": question_text, "answer": answer_text})
    return questions


# Ask one question
def ask_question(question):
    print("\nQuestion:")
    print(question['question'])
    user_answer = input("Your answer: ").strip()
    if user_answer.lower() == question['answer'].lower():
        print("Correct! ✅")
        return True
    else:
        print(f"Wrong ❌. Correct answer: {question['answer']}")
        return False


# Get a random question from a random file
def get_random_question():
    folder = "OTDB-Source-main"

    csv_files = [f for f in os.listdir(folder) if f.endswith(".csv")]
    chosen_file = random.choice(csv_files)

    questions = load_questions(os.path.join(folder, chosen_file))

    return random.choice(questions), chosen_file


# Main program
def main():
    print("🎯 Welcome to the Quizbowl Practice App!")
    print("========================================")
    print("Select a mode:")
    print("1. Multiple Choice Practice")
    print("2. Typed Answer Practice")
    print("========================================")

    mode = input("Enter 1 or 2: ").strip()

    score = 0
    total = 0

    while True:
        question, source_file = get_random_question()
        print(f"\n(From file: {source_file})")

        # MULTIPLE CHOICE MODE
        if mode == "1":
            # Check if question has options
            options = [question.get("Option A"), question.get("Option B"),
                       question.get("Option C"), question.get("Option D")]
            options = [opt for opt in options if opt]  # remove empty ones

            if options:
                print("\nQuestion:")
                print(question['question'])
                for i, opt in enumerate(options, start=1):
                    print(f"{i}. {opt}")

                user_input = input("Your answer (number): ").strip()
                if user_input.isdigit() and 1 <= int(user_input) <= len(options):
                    selected = options[int(user_input) - 1]
                    if selected.lower() == question['answer'].lower():
                        print("✅ Correct!")
                        score += 1
                    else:
                        print(f"❌ Wrong. Correct answer: {question['answer']}")
                else:
                    print("Invalid choice.")
            else:
                print("(No multiple-choice options found — skipping.)")

        # TYPED ANSWER MODE
        else:
            correct = ask_question(question)
            if correct:
                score += 1

        total += 1
        print(f"Score: {score}/{total}")

        cont = input("Do you want another question? (y/n): ").strip().lower()
        if cont != "y":
            break

    print(f"\nFinal Score: {score}/{total}")
    print("Thanks for practicing!")
if __name__ == "__main__":
    main()