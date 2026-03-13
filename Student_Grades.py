students = {}

while True :

    choice = input("\nEnter your choice : \n add update display exit -> ")
    
    if choice == "add":

        name = input("Enter student name : ")
        grade = input("Enter student grade : ")

        students[name] = grade
        print("Student added!")
        
    elif choice == "update":
        name = input("Enter student name : ")

        if name in students:
            grade = input("Enter new grade : ")
            
            students[name] = grade
            print("Grade updated")
            
        else : print("Student not found :(")
        
    elif choice == "display":

        if len(students) == 0:
            print("No students available")
        else:
            for name in students:
                print(name,":",students[name])
    
    elif choice == "exit":
        print("Program ended")
        break
    else :
        print("Invalid Choice ")
