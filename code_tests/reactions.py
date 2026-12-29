"""What the parody professor says about a grade from 0 to 100."""
import random

WIN = [
    "TREMENDOUS! Maybe the best code in the history of code. Everybody is saying it!",
    "GREAT job! So much winning, the tests are tired of winning!",
    "PERFECT! A beautiful, perfect solution. YOU'RE HIRED!",
]
DEAL = [
    "Not bad, not great. We can make a much better deal here!",
    "Some of it is good, I assume. The rest is a disaster. Fix it!",
    "Good energy, weak finish. Winners go for 100, believe me!",
]
LOSE = [
    "SAD! A total disaster. YOU'RE FIRED! (you can Check It again)",
    "WRONG! Very low-energy code. Even the compiler left early!",
    "FAKE CODE! It does nothing, and it does it very badly!",
]


def react(grade):
    if grade >= 100:
        return random.choice(WIN)
    if grade > 0:
        return random.choice(DEAL)
    return random.choice(LOSE)
