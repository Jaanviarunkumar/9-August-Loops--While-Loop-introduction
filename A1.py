total_chores = 4
original_count =  total_chores
print("Total Chores you have to finish today", original_count)
completed_count = 0
chore_num = 1
while chore_num<= total_chores:
    if chore_num == 1: next_chore = "Make your Bed!"
    elif chore_num == 2: next_chore = "Feed the pets."
    elif chore_num == 3: next_chore = "Brush your teeth."
    else: next_chore = "Have a healthy Breakfast and lots of Fun!"
    answer= input("Have you finished your chores, yes or no?")
    if answer == "yes":
        completed_count+=1
        chore_num+=1
        print("Great job! Chores Completed!")
    else:
        print("Okay, finish it and check it again.")
    print("Chores Remaining:", total_chores-completed_count )
    print()
print("All Chores Completed!!")
print("Now let's safely peek at an infinite loop....")
test_value=0
safety_counter=0
while test_value<=0:
    print("This condition never changes, so this could run FOREVER!")
    safety_counter+=1
    if safety_counter==3:
        print("Stopping here on Purpose")
        break
print("Chore Checklist Summary:")
print("Chores Assigned Today:", original_count)
print("Chores Completed:", completed_count)
print("Chores Remaining:", total_chores-completed_count)
