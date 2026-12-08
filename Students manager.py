LOS = []
Students = {}
def Add_a_Student():
    Name = input("Please enter your student's name: ")
    Students['Name'] = Name
    LOS.append(Name)
    print(f"Welcome {Students['Name']} to my school.")
def Remove_a_student():
    Rm = input("Please enter your student's name: ")
    if Rm in Students['Name']:
        print(f"Go away from {Students['Name']}, my school.")
        del Students['Name']
    else:
        print("Student not found")
def Add_a_score():
    Score = input("Please enter your student's score: ")
    Students['Score'] = Score
    print(f"Your {Students['Score']}'s score has been recorded.")
def Remove_a_score():
    Rm = input("Please enter your student's score: ")
    if Rm in Students['Score']:
        print(f"{Students['Score']} score is gone! Don't ask me to bring it back!")
        del Students['Score']
    else:
        print("Student not found")
def Canges_student_informations():
    Options = int(input("Please choice two options 1)Edit the student's score 2)Edit th estudent's name: "))
    if Options == 1:
        Edit_score = int(input("Please enter your student's score: "))
        Students['Score'] = Edit_score
        print(f"{Students['Score']} score has been updated successfully! Keep up the good work!")
    if Options == 2:
        Edit_name = input("Please enter your student's name: ")
        Students['Name'] = Edit_name
        print(f"{Students['Score']}'name has been changed successfully! Have a great day!")
while True:
    print("----------------------------------------")
    print("1.Add a student")
    print("2.Remove the student")
    print("3.Add a score")
    print("4.Remove a score")
    print("5.Changes student's informations")
    print("6.Exit")
    print("----------------------------------------")
    operator = int(input("Please enter your opthin: "))
    if operator == 1:
        Add_a_Student()
    elif operator == 2:
        Remove_a_student()
    elif operator == 3:
        Add_a_score()
    elif operator == 4:
        Remove_a_score()
    elif operator == 5:
        Canges_student_informations()
    elif operator == 6:
        print("Goodbye")
        break