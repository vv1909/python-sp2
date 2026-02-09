import random

def roll():
    return([random.randint(1,6), random.randint(1,6)])


win_sum = [7, 11]
lose_sum = [2,3,12]

goal = None

while True:
    dice = roll()
    sum = dice[0] + dice[1]

    print(f"Sum is {dice[0]} + {dice[1]} = {sum}")
    if goal is None:

        if sum in win_sum:
            print("You won!")
            break

        elif sum in lose_sum:
            print("You lose!!")
            break

        else:
            goal = sum
            print(f"Your goal is  {goal}")
    else:
        if sum == goal:
            print("You won!")
            break
        if sum == 7:
            print("You lose!")
            break
