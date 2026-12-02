class Student:
    def __init__(self, name, marks):
        self.__name = name
        self.__marks = marks

    def update_marks(self, new_marks):
        self.__marks = new_marks
        print("Marks updated successfully!")

    def display_details(self):
        print("Student Name:", self.__name)
        print("Student Marks:", self.__marks)

s1 = Student("Swetha", 85)
s1.display_details()
s1.update_marks(95)
s1.display_details()
s1.__marks = 100
print("After direct modification:")
s1.display_details()
