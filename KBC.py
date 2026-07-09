questions = ["ques1. Find the missing number in the series:2, 6, 12, 20, ? , 42",
             "ques2. Find the odd one out:14, 28, 35, 46, 56, 84",
            "ques3. If CAT = 3120, then DOG = ?",
            "ques4. All roses are flowers. Some flowers fade quickly.Conclusion:- Some roses fade quickly.- All flowers are roses.",
            "ques5. Pointing to a man, Rina said, “He is the son of my grandfathers only son.”How is the man related to Rina?",
            "ques6. A man walks 4 km north, then 3 km east, then 4 km south. How far is he from the starting point?",
            "ques7. Five friends are sitting in a row. A is left of B, C is right of B, D is left of E but right of A. Who is in the middle?",
            "ques8. HAND : FINGER :: TREE : ?",
            "ques9. If 3 workers can complete a task in 12 days, how many days will 6 workers take"
            ]

options = [[28, 30, 32, 34],
           [56, 84, 35, 46],
           [4157,4150,4156,4160],
           ["only 1 follows", "only 2 follows", "both follows", "neither follows"],
           ["Brother","Cousin","Uncle", "Father"],
           ["3 Km", "4 Km", "5 Km", "7 Km"],
           ["A", "B", "C", "D"],
           [ "Leaf", "Branch", "Root", "Bark"],
           [6, 8, 10, 12 ]
            ]

answers = [2,3,1,4,1,3,4,2,1]
levels = [1000,5000,10000,15000,20000,25000,30000,35000,40000]
money = 0
for i in range(0,len(questions)):
    print(f"Question {i+1} for Rs.",levels[i])
    print(questions[i])
    #Display options
    print(f"1. {options[i][0]}   2. {options[i][1]}")
    print(f"3. {options[i][2]}   4. {options[i][3]}")
    user_choice = int(input("Enter your choice (1-4): "))
    if(user_choice == answers[i]):
        money = levels[i]
        print(f"Correct.... you have won {money}")
    else:
        print("Wrong answer!! Game over")
        if i>0 :
            money = levels[i-1]
            break
        else :
            money =0
            break


print("-----------------------------------------")
print("Final amount won:",money)
print("Thank you for playing")

