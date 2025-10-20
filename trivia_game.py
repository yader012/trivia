"""
Filename: trivia_game.py
Author: <Lastname, Firstname>
Created: <09/11/2025>
Instructor: Holtslander
"""
score = 0
correct = 0

# q1 = input("what is the capital of france?\n").lower()
# if q1 == "paris":
#     score = score + 2
#     correct = correct + 1
# else:
#     if score > 0:
#         score = score - 1

q1 = input("who is the number 1 hero in to be hero x\n").lower()
if q1 == "x":
    score = score + 1
    correct = correct + 1
else:
    if score > 0:
        score = score - 1

q2 = input("Who is the number 10th hero in to be hero x?\n").lower()
if q2 == "lin ling":
    score = score + 10
    correct = correct + 1
else:
    if score > 0:
        score = score - 10

q3 = input("Who is the number 8th hero in to be hero x?\n").lower()
if q3 == "ahu":
    score = score + 8
    correct = correct + 1
else:
    if score > 0:
        score = score - 8

q4 = input("Who is the number 7th hero in to be hero x?\n").lower()
if q4 == "luck cyan":
    score = score + 7
    correct = correct + 1
else:
    if score > 0:
        score = score - 7

q5 = input("Who is the number 9th hero in to be hero x?\n").lower()
if q5 == "yang cheng":
    score = score + 9
    correct = correct + 1
else:
    if score > 0:
        score = score - 9

print(score, correct)