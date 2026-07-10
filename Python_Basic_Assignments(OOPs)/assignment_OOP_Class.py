# ==========================================
# EXERCISE 1 & 3: Class Creation & Encapsulation
# ==========================================
class Student:
    def __init__(self, name: str, age: int, grade: str):
        self.name = name
        self.grade = grade
        # Exercise 3: Use a double underscore '__' to make the age attribute private
        self.__age = age 

    # Getter method to safely retrieve private age
    def get_age(self) -> int:
        return self.__age

    # Setter method to safely update and validate private age
    def set_age(self, new_age: int):
        if new_age > 0:
            self.__age = new_age
        else:
            print("Error: Age must be a positive number.")

    # Exercise 1 Method
    def display_info(self) -> str:
        return f"Student Name: {self.name} | Age: {self.__age} | Grade: {self.grade}"


# ==========================================
# EXERCISE 2: Inheritance
# ==========================================
class HighSchoolStudent(Student):
    def __init__(self, name: str, age: int, grade: str, grade_level: str):
        # super().__init__ calls the constructor of the parent Student class
        super().__init__(name, age, grade)
        self.grade_level = grade_level

    # Method Overriding: Changing how display_info behaves for HighSchoolStudent
    def display_info(self) -> str:
        # Use get_age() since __age is private to the parent class
        return f"High School Student: {self.name} | Age: {self.get_age()} | Overall Grade: {self.grade} | Level: {self.grade_level}"


# ==========================================
# EXERCISE 4: Polymorphism
# ==========================================
# This function doesn't care if you pass a Student or a HighSchoolStudent. 
# It dynamically executes the correct 'display_info()' variant at runtime.
def print_student_info(student_obj):
    print(student_obj.display_info())


# --- Testing the Solutions ---
if __name__ == "__main__":
    print("--- 1. Testing Class Creation & Encapsulation ---")
    student1 = Student("Alice", 15, "A")
    print(f"Initial age via getter: {student1.get_age()}")
    student1.set_age(16) # Updating via setter
    print(f"Updated info:")
    print_student_info(student1)
    
    print("\n--- 2. Testing Inheritance ---")
    hs_student = HighSchoolStudent("Bob", 17, "B+", "Senior")
    print_student_info(hs_student)
    
    print("\n--- 3. Testing Polymorphism List ---")
    # A mixed list containing both types of objects
    classroom = [student1, hs_student]
    for person in classroom:
        print_student_info(person)