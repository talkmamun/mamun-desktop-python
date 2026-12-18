
from abc import ABC, abstractmethod
import json, os

# ==========================================
# Parent Abstract Class
# ==========================================

class Student(ABC):

    def __init__(self, student_id="", student_name="",  age="", department="", phoneno="", email="", pin="1234"):

        self.student_id   = student_id
        self.student_name = student_name

        # Encapsulation: Private Attribute
        
        self.age = age
        self.department = department
        self._phoneno = phoneno  # Protected

        self.__email = email  # Private 
        self.__pin = pin      # Private   
       

    # Encapsulation: Getter
    @property
    def email(self):
        return self.__email
    

    # Encapsulation: Setter
    @email.setter
    def email(self, new_email):
        if new_email and "@" not in new_email:
            raise ValueError("Invalid email address")

        self.__email = new_email

    # Parent Method
    def display_info(self):
        print("-" * 45)
        print(f"{'Student ID' :<18}: {self.student_id}")
        print(f"{'Student Name':<18}: { self.student_name}")
        print(f"{'Email' :<18}: {self.email}")
        print(f"{'Age' :<18}: {self.age}")
        


    @abstractmethod
    def get_student_type(self):
        pass

    # Method Overloading using *args
    def calculate_result(self, *marks):

        if len(marks) == 0:
            return 0

        total = sum(marks)
        average = total / len(marks)

        return average


    @abstractmethod
    def to_dict(self):

        return {
            "student_id": self.student_id,
            "student_name": self.student_name,
            "age": self.age,
            "department": self.department,
            "phoneno": self._phoneno,
            "email": self.email,
            "student_type": self.get_student_type()
        }

# ==========================================
# Undergraduate Student
# ==========================================

class UndergraduateStudent(Student):

    def __init__(self,   student_id="", student_name="", age="", department="", phoneno="", email="", pin="1234" ,  subject_name=""):
        super().__init__( student_name=student_name, student_id=student_id, age=age, department=department, phoneno=phoneno, email=email, pin=pin)
       
        self.subject_name = subject_name

    # Method Overriding
    def display_info(self):
        super().display_info()
        
        print(f"{'Department'  :<18}: {self.department}")
        print(f"{'Subject Name':<18}: {self.subject_name}")
        print(f"{'Student Type':<18}: {self.get_student_type()}")
        print("-" * 45)

    def get_student_type(self):
        return "Undergraduate Student"


    def to_dict(self):

        data = super().to_dict()
    
        data["subject_name"] = self.subject_name

        return data

# ==========================================
# Graduate Student
# ==========================================

class GraduateStudent(Student):

    def __init__(self, student_id="", student_name="", age="",  department="", phoneno="", email="", pin="" ,      research_topic="", ):

        super().__init__(student_id=student_id, student_name=student_name, age=age, department=department, phoneno=phoneno, email=email, pin=pin)
        self.research_topic = research_topic

    # Method Overriding
    def display_info(self):
        super().display_info()
        print(f"{'Research Topic':<18}: {self.research_topic}")
        print(f"{'Student Type'  :<18}: {self.get_student_type()}")


        #print(f"{'Student Type':<18}: {self.get_student_type()}")
        print("-" * 45)

    def get_student_type(self):
        return "Graduate Student"

    def to_dict(self):

        data = super().to_dict()

        data["research_topic"] = self.research_topic

        return data


#----------------------------------------------------------
def save_students(student_list, file_name):


    # with open(file_name, "a", encoding="utf-8") as file:

    #     for student in student_list:

    #         json.dump(student.to_dict(), file, indent=4  )
    #         file.write("\n")

            
    print("save to file start ")
    student_data = []

    for student in student_list:
        #student_data.append(student.to_dict())
        student_data.append(student)

    print("student_data(save) : " , student_data )

    with open(file_name, "w", encoding="utf-8") as file:

        json.dump(
            student_data,
            file,
            indent=4
        )


    print("Student data saved successfully!")



#------------------------------------------------------------
def load_students(file_name):

    try:

        with open(file_name, "r", encoding="utf-8") as file:
            students_data = json.load(file)
            print("type(students_data) : ", type(students_data),"\n")

        return students_data

    except FileNotFoundError:

        print("Student file not found!")

        return []

    except json.JSONDecodeError:

        print("Invalid JSON file!")

        return []

    
#------------------------------------------------------------
def display_students_from_file(file_name):

    students_data = load_students(file_name)

    print("Successfully load students data from file(students_data) ", students_data )

    for student in students_data:

        print("\n", "-"*45)

        for key, value in student.items():
            print(f"{key:<18}: {value}")
        
        #print(f"{'Research Topic':<18}: {self.research_topic}")

    return students_data


#------------------------------------------------------------
def display_students_from_file2_vertically_list(file_name):

    students_data = load_students(file_name)

    if not students_data:
        print("No student records found!")
        return []

    print("\nTotal Students:", len(students_data))

    for index, student in enumerate(students_data, start=1):

        print("\n" + "=" * 50)
        print(f"           STUDENT INFORMATION #{index}")
        print("=" * 50)

        for key, value in student.items():

            # Format field names
            display_name = key.replace("_", " ").title()

            print(f"{display_name:<20}: {value}")

        print("-" * 50)

    return students_data


def display_students_horizontally(file_name):

    students_data = load_students(file_name)

    if not students_data:
        print("No student records found!")
        return []

    # Table header
    print("\n" + "=" * 125)

    print(
        f"{'ID':<8}"
        f"{'Student Name':<18}"
        f"{'Age':<6}"
        f"{'Department':<15}"
        f"{'Phone':<16}"
        f"{'Email':<25}"
        f"{'Student Type':<22}"
        f"{'Subject':<15}"
    )

    print("-" * 125)

    # Student records
    for student in students_data:

        print(
            f"{str(student.get('student_id', '')):<8}"
            f"{student.get('student_name', ''):<18}"
            f"{str(student.get('age', '')):<6}"
            f"{student.get('department', ''):<15}"
            f"{student.get('phoneno', ''):<16}"
            f"{student.get('email', ''):<25}"
            f"{student.get('student_type', ''):<22}"
            f"{student.get('subject_name', student.get('research_topic', '')):<15}"
        )

    print("=" * 125)

    return students_data
    

#------------------------------------------------------------
def create_student_objects(student_data): 

    student_list = []

    for data in student_data:

        if data["student_type"] == "Undergraduate Student":

            student = UndergraduateStudent(
                student_id=data["student_id"],
                student_name=data["student_name"],
                age=data["age"],
                department=data["department"],
                phoneno=data["phoneno"],
                email=data["email"],
                subject_name=data["subject_name"]
            )

        elif data["student_type"] == "Graduate Student":

            student = GraduateStudent(
                student_id=data["student_id"],
                student_name=data["student_name"],
                research_topic=data["research_topic"],
                email=data["email"]
            )

        else:
            continue

        student_list.append(student)

    return student_list

#------------------------------------------------------------



def check_file_exists(file_name):
    if os.path.exists(file_name):
        return True
    else:
        print("File does not exist.")   
        return False

#------------------------------------------------------------
def input_undergraduate_student():

    print("\n--- Undergraduate Student Information ---")

    student_id = (input("Enter Student ID(int): "))
    student_name = input("Enter Student Name: ")
    age = (input("Enter Age(int): "))
    department = input("Enter Department: ")
    email = input("Enter Email: ")
    subject_name = input("Enter Subject Name: ")

    us = UndergraduateStudent(
        student_name=student_name,
        student_id=student_id,
        age=age,
        department=department,
        email=email,
        subject_name=subject_name
    )

    return us

#------------------------------------------------------------

def input_graduate_student():

    print("\n--- Graduate Student Information ---")

    student_id = (input("Enter Student ID: "))
    student_name = input("Enter Student Name: ")
    age = (input("Enter Age: "))
    research_topic = input("Enter Research Topic: ")
    email = input("Enter Email: ")

    gs = GraduateStudent(
        student_name=student_name,
        student_id=student_id,
        age=age,
        research_topic=research_topic,
        email=email
    )

    return gs

#------------------------------------------------------------

#------------------------------------------------------------

#------------------------------------------------------------


#------------------------------------------------------------

