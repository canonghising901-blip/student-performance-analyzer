import numpy as np

def generate_dataset(num_students=100,nums_subjects=5):
    np.random.seed(42)
    marks=np.random.randint(35,100,size=(num_students,nums_subjects))
    return marks


def calculate_student_statistics(marks):
    total_marks=np.sum(marks,axis=1)
    average_marks=np.mean(marks,axis=1)
    return total_marks,average_marks

def calculate_subject_statistics(marks):
    total_per_subject=np.sum(marks,axis=0)
    average_per_sub=np.mean(marks,axis=0)
    toughest_subject=np.argmin(average_per_sub)
    easiest_subject=np.argmax(average_per_sub)
    return total_per_subject,average_per_sub,toughest_subject,easiest_subject

def rank_students(total_marks):
    return np.argsort(total_marks)[::-1]

def assign_grades(average_marks):
    choices=["A","B","C","D"]
    conditions=[average_marks>=90,
                average_marks>=80,
                average_marks>=70,
                average_marks>=60]
    grade=np.select(conditions,choices,default='F')
    return grade

def get_pass_status(student_marks):
    return np.all(student_marks>=40)

def generate_report(student_id,marks,total_marks,average_marks,grades,rankings,subjects):

    index=student_id-1
    print("="*35)
    print("        STUDENT REPORT CARD")
    print("="*35)

    student_marks=marks[index]
    print(f"Student ID  : {student_id}")
    print()
    print(f"SUBJECTS    | MARK")
    for subject,mark in zip(subjects,student_marks):
        print(f"{subject:<12}: {mark}")

    print("-"*35)
    print(f"Total       : {total_marks[index]}")
    print(f"Average     : {average_marks[index]:.2f}")

    rank=np.where(rankings==index)[0][0]+1
    print(f"Rank        : {rank}")

    print(f"Grade       : {grades[index]}")

    status="PASS" if get_pass_status(student_marks>=40) else "FAIL"
    print(f"Status      : {status}")


def main():
    strength_of_students=int(input("Enter number of students:"))
    dataset=generate_dataset(strength_of_students)
    totalmarks,averagemarks=calculate_student_statistics(dataset)
    total_per_sub,average_per_sub,toughest_sub,easiest_sub=calculate_subject_statistics(dataset)
    
    
    subjects=["Math","Physics","English","Chemistry","Computer"]
    ranking_f_stds=rank_students(totalmarks)
    
    grades=assign_grades(averagemarks)
    
    
    
    student_id=int(input("Enter student id : "))
    if 0<student_id<=len(dataset):

        
        generate_report(student_id,dataset,totalmarks,averagemarks,grades,ranking_f_stds,subjects)
    else:
        print("Invalid Id!!")
main()