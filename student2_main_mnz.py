
import os 
from Student2_function_class_mnz import (UndergraduateStudent, GraduateStudent, save_students, load_students, create_student_objects,
                                         check_file_exists, input_undergraduate_student ,    input_graduate_student, display_students_from_file,
                                         display_students_from_file2_vertically_list, display_students_horizontally )


# ==========================================
# Main Program
# ==========================================

os.system("cls")

#us = UndergraduateStudent(  101, "US.AAAA", "Mathematics", "us@gmail.com" )
students = []

file_name="students.json"

students = load_students(file_name)

display_students_from_file(file_name)

while True:

    print("\n===== STUDENT MANAGEMENT SYSTEM =====")
    print("1. Add Undergraduate Student")
    print("2. Add Graduate Student")
    print("3. Display Students from List")
    print("4. Display Students from File")
    print("5. Display Students from File (vertically )")
    print("6. Display Students from File (Horizontally )")

    print("Q/q/E/e/0. Exit")

    choice = input("Enter your choice: ")


    if choice == "1": # Add new data 

        us = input_undergraduate_student()  # Class
        print("type(us) : " , type(us))
        
        student_data_dict = us.to_dict()  # Convert to dic 

        print("type(student_data)    : ", type(student_data_dict))
        print("student_data (single) : ", student_data_dict)
        
        students.append(student_data_dict) 

        print(" students : ",  students )

        #students_tmp.append(student_data)
        #print("students_tmp (list) : ", students_tmp)   

        save_students(students, file_name)
        print("Save student data successfully . . . ")  

        #student_data.append_to_file(student_data)

        print("Undergraduate student added successfully!")



    elif choice == "2":

        gs = input_graduate_student()
        
        student_data_dict = gs.to_dict()  # Convert to dic 
        students.append(student_data_dict) 
        save_students(students, file_name)

        #students.append(gs)

        print("Graduate student added successfully!")


    #print("3. Display Students from List")
    #print("4. Display Students from File")
    #print("4. Display Students from File with ")


   
    elif choice == "3":

        students_list_class = create_student_objects(students)      # From list of dictionary to list of objects(class) 
        print("\nstudents_list_class : ", students_list_class, "\n")

        print("Display Student from List/Class \n")

        for student in students_list_class:
            print("\nDisplay section student : ", type(student) )
            student.display_info()
    
    
    elif  choice == "4":
         display_students_from_file (file_name)  #Using key & valu


    elif  choice == "5":
         display_students_from_file2_vertically_list (file_name)  #Using key & valu


    elif  choice == "6":
         display_students_horizontally(file_name)



    elif choice in("0","Q", "q","E","e" ) :
        print("Thank you!")
        break

    else:
        print("Invalid choice!")





print("\n========== Test ==========\n")

print("Pin Access from main block(test) : " ,      us._Student__pin)        # Pin Private 
print("email Access from main block(test) : " ,    us._Student__email)      # email private
print("Phone no Access from main block(test) : " , us._phoneno)             # phone no protected


print("\n========== Start ==========\n")


# Polymorphism
student_list = [us,  gs]



for student in student_list:
    print("--------------------------")
    student.display_info()



for student in student_list:
    student_data = student.to_dict()
    print("\nStudent Data Dictionary : ", student_data)



# ==========================================
# Save Student Data
# ==========================================

file_name = "students.json"

if not check_file_exists(file_name):
    crete_file = open(file_name, "w")
    crete_file.close()  

save_students(student_list, file_name)


# ==========================================
# Load Student Data
# ==========================================

student_data = load_students(file_name)  # Load student data at List 


# Convert dictionaries into objects
loaded_students = create_student_objects(student_data)


# ==========================================
# Display Loaded Student Data
# ==========================================

print("\n========== Loaded Student Records ==========\n")

for student in loaded_students:

    print("--------------------------")

    student.display_info()


print("\n========== End ==========")





# Method Overloading
print("\n========== Result Calculation ==========")

print("Two Subjects Average :", us.calculate_result(60, 90))

print("Three Subjects Average :",
      us.calculate_result(70, 90, 85))


# Encapsulation
print("\n========== Email Update ==========")

us.email = "newus@gmail.com"
print("Updated Email :", us.email)


print("\n========== End ==========")
