guessing = True

print("Choose a number 0-100")
max1 = 100
min1 = 0
attempts = 1

list1 = ["higher", "lower", "yes"]
def guess(guess_num):
    print(f"Is the number {guess_num}? Higher/Lower/Yes")
    attempts += 1
    outcome = input()
    while outcome not in list1:
        print("Not a valid answer, choose again. Higher/Lower/Yes")
        outcome = input()

    return outcome


while guessing:
    if min1 > max1:
        print("You didn't choose a number between 0-100")
        guessing = False
        break
    guess_num = (max1 - min1)//2 + min1
    out = guess(guess_num)



    if out == "higher":
        min1 = guess_num + 1
    elif out == "lower":
        max1 = guess_num - 1
    else:
        guessing = False
        print(f"Your number is {guess_num} and it took {attempts} attempts.")
    
    print(f"Max: {max1}")
    print(f"Min: {min1}")
    
