

scores = []


for i in range(1, 6):
    score = input(f"Enter Quiz {i} score: ")
    scores.append(score)

print("===== QUIZ SCORE REPORT =====")
print(f"Number of Quizzes: {len(scores)}")
print(f"Total Scores: {sum(scores)}")
print(f"Highest Score: {max(scores)}")
print(f"Lowest Score: {min(scores)}")
print(f"Ascending: {sorted(scores)}")
