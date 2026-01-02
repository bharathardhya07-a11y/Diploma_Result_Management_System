#   STUDENT REGISTRATION
import os
def register_student():
    print("\n========STUDENT REGISTRATION========")
    roll_no = input("Ennter your Register Number: ").strip()
    name = input("Enter your name: ").strip().upper()
    branch = input("Enter your branch: ").strip().upper()
    semester = input("Enter your semester: ").strip()
    college = input("Enter your college name: ").strip().upper()
    # file exists or not
    file_exists = os.path.exists("students.csv")

    # check for duplicate roll number
    if file_exists:
        with open("students.csv", "r") as f:
            for line in f:
                if line.startswith(roll_no + ","):
                    print("Roll Number already Registerd")
                    return
    # save data
    with open("students.csv", "a") as f:
        if not file_exists:
         f.write("Roll_no, Name, Branch, Semester, College\n")
        f.write(f"{roll_no},{name},{branch},{semester},{college}\n")
     
    print("Student Registration Successfull! ")

register_student()
  # details of student
def get_Student_by_roll(roll_no):
    with open("students.csv", "r") as f:
        lines = f.readlines()
    for line in lines[1: ]:
        data = line.strip().split(",")

        if data[0] == roll_no:
            return{
            "Roll_no" : data[0],
            "Name": data[1],
            "Branch": data[2],
            "Semester": data[3],
            "College": data[4]}
    return None
#  sujects details
def Enter_subjects():
    subjects ={}
    n = int(input("Enter Number of subjects: "))
    for i in range(n):
        print(f"\nSubject{i + 1}")
        name = input("Enter the Subject name: ")
        CE = int(input("Enter the credit Earned: "))
        IA_marks = int(input("Enter The Internal Marks: "))
        see_marks = int(input(f"Enter semester exam marks: "))
        subjects[name] = {
            "CE": CE,
            "IA_marks": IA_marks,
            "SEE_marks":see_marks
        }
    return subjects



# converting the SEE_Marks  and IA marks  into gradepoints
def Calculate_Grade_points(total_marks):
    if total_marks >= 91 and total_marks <= 100:
        return 10
    elif total_marks >= 81 and total_marks <= 90:
        return 9
    elif total_marks >= 71 and total_marks <= 80:
        return 8
    elif total_marks >= 61 and total_marks <= 70:
        return 7
    elif total_marks >= 51 and total_marks <= 60:
        return 6
    elif total_marks >= 45 and total_marks <= 50:
        return 5
    elif total_marks >= 40 and total_marks <= 44:
        return 4
    else:
        return 0
    
#  calculate subject grade points
def calculate_subject_results(subjects):
    for subject in subjects :
        IA = subjects[subject]["IA_marks"]
        SEE = subjects[subject]["SEE_marks"]

        total = IA + SEE
        GP = Calculate_Grade_points(total)
        subjects[subject]["Total"] = total
        subjects[subject]["Grade_Points"] = GP
    return subjects

# calculate credit points
def Calculate_credit_points(subjects):
    for subject in subjects:
        credits = subjects[subject]["CE"]
        GP = subjects[subject]["Grade_Points"]
        credit_points = credits * GP
        subjects[subject]["Credit_Points"] = credit_points
    return subjects

# claculate SGPA 
def calculate_SGPA(subjects):
    total_cp = 0
    total_credits = 0
    for subject in subjects:
        gp = subjects[subject]["Grade_Points"]
        credits = subjects[subject]["CE"]
        cp = subjects[subject]["Credit_Points"]

        if gp > 0:
            total_cp += cp
            total_credits += credits
    if total_credits == 0:
        return 0
    SGPA = total_cp / total_credits
    return round(SGPA,2)

# display the result
def display_result( roll_no, student,subjects, SGPA):
     sub = ""
     for subject in subjects:
        s = subjects[subject]
        sub += f"{subject:<15}: {s["CE"]:<15}{s["IA_marks"]:<15}{s["SEE_marks"]:<15}{s["Grade_Points"]:<15}{s["Credit_Points"]:<15}\n"
     report = f""" 
====================================================================================
DIPLOMA SEMESTER RESULT
=================================================================================== 
REGISTER NUMBER   : {roll_no}
STUDENT NAME      : {student["Name"]}
SEMESTER          : {student["Semester"]}
BRANCH            : {student["Branch"]}
COLLEGE           : {student["College"]}
----------------------------------------------------------------------------------------------
SUBJECT NAME           CREDITS_EARNED    IA_MARKS    SEE_MARKS    GRADE_POINTS    CREDIT_POINTS
"""  
     report +=sub
     report += f"""
=========================================================================================
SGPA           : {SGPA}\n
========================================================================================="""
     print(report)
     return report
def main():
     roll_no = input("Enter Register Number: ")
     student = get_Student_by_roll(roll_no)
     subjects = Enter_subjects()
     subjects = calculate_subject_results(subjects)
     subjects = Calculate_credit_points(subjects)
     SGPA = calculate_SGPA(subjects)
     report = display_result( roll_no, student,subjects, SGPA)
     with open(f"RESULTS/{roll_no}_result.txt", "w") as f:
          f.write(report)

main()
