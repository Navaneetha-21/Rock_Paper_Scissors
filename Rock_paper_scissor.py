import random
user_wins =0 
commputer_wins = 0
options= ["rock" ,"paper","scissors"]
max_score = int(input("Enter A Maximum Score:"))
history_of_the_game = []

while user_wins < max_score and commputer_wins < max_score:
    user_input = input("Type Rock/paper/Scissors or Q to quit:").lower()
    if user_input == "q":
        break

    if user_input not in options:
        print("invalid input! Try Again..")
        continue

    random_number = random.randint(0,2)
    #rock :0 paper :1 scissors:2
    computer_pick = options[random_number]
    print("Computer picked",computer_pick,".")

    if  user_input == computer_pick:
        print("It's a Tie!!")

    if user_input == "rock" and computer_pick == "scissors":
        print("You Won!.")
        user_wins += 1  
    
    elif user_input == "paper" and computer_pick == "rock":
        print("You Won!.")
        user_wins += 1
    elif user_input == "scissors" and computer_pick == "paper":
        print("You Won.!")
        user_wins +=1
    else:
        print("You Lost.!")
        commputer_wins +=1
    history_of_the_game.append((user_input,computer_pick))
    print("Your Score is :-->>",user_wins," ","Computer_score is :--->>",commputer_wins)
print("Game History!")
for i , (user,comp)  in enumerate(history_of_the_game,1):
    print(f"In Round:{i} You_picked = {user} and Computer_picked = {comp}")
print("You Won ",user_wins,"Times")
print("Computer Wins",commputer_wins,"Times")
print("Good Bye.!")

