import json
import random

with open("Data.json", "r") as f:
    questions = json.load(f)

selected = random.sample(questions, min(10, len(questions)))
score = 0

print("🎯 Welcome to the Quiz Game!")
print("You’ll get 10 random questions.\n")

letter_map = ["a", "b", "c", "d"]  # map numbers to letters

for q in selected:
    print("\n" + q["question"])

    for i, option in enumerate(q["options"]):
        print(f"{letter_map[i]}. {option}")

    choice = input("Enter your choice (a-d or 1-4): ").strip().lower()

    # Allow both numbers and letters
    if choice.isdigit():
        index = int(choice) - 1
        if 0 <= index < len(q["options"]):
            selected_letter = letter_map[index]
        else:
            print("❌ Invalid option number! Skipping question.")
            continue
    elif choice in letter_map:
        selected_letter = choice
    else:
        print("❌ Invalid input! Skipping question.")
        continue

    if selected_letter == q["answer"].lower():
        print("✅ Correct!")
        score += 1
    else:
        correct_index = letter_map.index(q["answer"].lower())
        print(f"❌ Wrong! Correct answer: {letter_map[correct_index]}. {q['options'][correct_index]}")

print("\n🎉 Quiz Over!")
print(f"Your final score: {score}/{len(selected)}")
percentage = (score / len(selected)) * 100
print(f"Accuracy: {percentage:.1f}%\n")