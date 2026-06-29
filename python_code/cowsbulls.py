def check(number, solution):
    bulls = 0
    cows = 0
    for digit in range(len(number)):
        if number[digit] in solution:
            if number[digit] == solution[digit]:
                bulls +=1
            else:
                cows += 1
    return bulls, cows

def get_next_sol(number, possible_solutions, bulls, cows):
    new_solutions = []
    for solution in possible_solutions:
        sb, sc = check(number, solution)
        if sb == bulls and sc == cows:
            new_solutions.append(solution)
    return new_solutions

def permutations(digits, length):
    perms = []
    if length == 1:
        for digit in digits:
            perms.append([digit])
    else:
        bperms = permutations(digits, length-1)
        for perm in bperms:
            setperm = set(perm)
            for digit in digits:
                if digit not in setperm:
                    cperm = perm.copy()
                    cperm.append(digit)
                    perms.append(cperm)
    return perms

def main():
    possible_solutions = list(permutations(range(10), 4))
    moves = 0
    while possible_solutions:
        guess = possible_solutions[0]
        print(f"Try {guess}")
        bulls, cows = list(map(int, input().split()))
        moves += 1
        if bulls == 4:
            print(f"{guess} is the solution! It took {moves} moves to get this number.")
            break
        possible_solutions = get_next_sol(guess, possible_solutions, bulls, cows)
    print("No possible value, possible misinput")

main()