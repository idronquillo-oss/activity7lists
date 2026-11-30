scores = []

for i in range(1, 6):
    score = int(input(f"Enter Score {i}: "))

    while score < 0 or score > 10:
        print("Invalid score!")
        score = int(input(f"Enter Score {i}: "))

    scores.append(score)

original = scores.copy()

print("Original Scores:", scores)
print("Backup successfully created.")

choice = 0

while choice != 12:
    print("\n1. Display Scores")
    print("2. Add Score")
    print("3. Insert Score")
    print("4. Remove Score")
    print("5. Remove Last Score")
    print("6. Search Score")
    print("7. Generate Statistics")
    print("8. Sort Scores")
    print("9. Reverse Scores")
    print("10. Clear Scores")
    print("11. Restore Original Scores")
    print("12. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        print("Current Scores:", scores)

    elif choice == 2:
        score = int(input("Enter score to add: "))
        while score < 0 or score > 10:
            print("Invalid score!")
            score = int(input("Enter score to add: "))
        scores.append(score)
        print("Updated Scores:", scores)

    elif choice == 3:
        score = int(input("Enter score to insert: "))
        while score < 0 or score > 10:
            print("Invalid score!")
            score = int(input("Enter score to insert: "))

        index = int(input("Enter index: "))
        while index < 0 or index > len(scores):
            print("Invalid index!")
            index = int(input("Enter index: "))

        scores.insert(index, score)
        print("Updated Scores:", scores)

    elif choice == 4:
        score = int(input("Enter score to remove: "))
        if score in scores:
            scores.remove(score)
            print("Updated Scores:", scores)
        else:
            print("Score not found.")

    elif choice == 5:
        if len(scores) > 0:
            print("Removed Score:", scores.pop())
            print("Updated Scores:", scores)
        else:
            print("No scores available.")

    elif choice == 6:
        score = int(input("Enter score to search: "))
        if score in scores:
            print("Number of Occurrences:", scores.count(score))
            print("First Index:", scores.index(score) + 1)
        else:
            print("Score not found.")

    elif choice == 7:
        if len(scores) > 0:
            print("===== SCORE STATISTICS =====")
            print("Scores:", scores)
            print("Number of Scores:", len(scores))
            print("Total Score:", sum(scores))
            print(f"Average Score: {sum(scores)/len(scores):.2f}")
            print("Highest Score:", max(scores))
            print("Lowest Score:", min(scores))
        else:
            print("No scores available.")

    elif choice == 8:
        order = input("Ascending (A) or Descending (D)? ").upper()
        while order != "A" and order != "D":
            print("Invalid choice!")
            order = input("Ascending (A) or Descending (D)? ").upper()

        if order == "A":
            scores.sort()
        else:
            scores.sort(reverse=True)

        print("Sorted Scores:", scores)

    elif choice == 9:
        scores.reverse()
        print("Reversed Scores:", scores)

    elif choice == 10:
        scores.clear()
        print("All scores have been cleared.")
        print("Current Scores:", scores)

    elif choice == 11:
        scores = original.copy()
        print("Original scores successfully restored.")
        print("Current Scores:", scores)

    elif choice == 12:
        print("Thank you for using the system!")

    else:
        print("Invalid menu choice!")

# hi sir if you see this, it genuinely took me 3 times as long as the other two activities combined x
































