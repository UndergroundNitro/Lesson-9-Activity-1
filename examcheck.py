med = input("Do you have a medical cause for missing the exam? (yes/no): ")
if med.lower() == "yes":
    print("You are excused from the exam.")
elif med.lower() == "no":
    attendance = input("What is your attendance percentage? ")
    if float(attendance) <= 75:
        print("You are not excused from the exam.")
    else:
        print("You are excused from the exam.")
else:
    print("Invalid input. Please enter 'yes' or 'no'.")