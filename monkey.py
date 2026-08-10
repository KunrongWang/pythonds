import random

def generateLetter(stringlen):
    alphabet = "abcdefghijklmnopqrstuvwxyz ,.!"
    letters = []
    for _ in range(stringlen):
        letters.append(random.choice(alphabet))
    result = ''.join(letters)
    return result

def score(guess, goal):
    score = 0
    for i in range(len(goal)):
        if goal[i] == guess[i]:
            score += 1
    return score / len(goal) * 100

def improveGuess(guess, goal):
    new_guess = list(guess)
    for i in range(len(goal)):
        if guess[i] != goal[i]:
            new_guess[i] = random.choice("abcdefghijklmnopqrstuvwxyz ,.!")
    return ''.join(new_guess)

def main():
    goal = "hello, world!"
    guess = generateLetter(len(goal))
    attempts = 0
    best_score = 0
    while guess != goal and attempts < 1000000:
        attempts += 1
        guess = improveGuess(guess, goal)
        current_score = score(guess, goal)

        if current_score > best_score:
            best_score = current_score
            best_guess = guess
        print(f"Attempt {attempts}: {guess} (Score: {current_score:.2f}%)")

    if guess == goal:
        print(f"Goal reached in {attempts} attempts: {guess}")
    else:
        print(f"Goal not reached after {attempts} attempts. best guess: {best_guess} (Score: {best_score:.2f}%)")

if __name__ == "__main__":
    main()