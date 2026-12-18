def average(each_student_scores):
    return sum(each_student_scores) / len(each_student_scores) 

def read_scores(prompt):
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Thats not a number. try again")         

def main():
    students_results_ave = {}
    student_results = {} 
    list_students = {}
    
    while True:
        list_student = {}
        student = input("Enter student name: ").capitalize()
        if student in list_students:
            print(f"{student} is in the list, enter another name")
            continue 
        
        each_student_scores = [read_scores(f"Enter score {i+1}/3: ") for i in range(3)]
        list_student[student] = each_student_scores
        
        ave = average(each_student_scores)
        students_results_ave[student] = ave
        each_student_states = "PASS" if ave >= 80 else "FAIL"
        print(f"{student} with {ave:.2f} {each_student_states}")
        
        if input("Add another student (y/n): ").lower() != "y":
            break
    print(list_students)
    print("=" * 60)
    best_student = max(students_results_ave, key = students_results_ave.get) 
    best_student_states = "PASS" if students_results_ave[best_student] >= 80 else "FAIL" 
    print(f"Best student: {best_student} with {students_results_ave[best_student]:.2f} {best_student_states}") 
    
    
if __name__ == "__main__":
    main()
    