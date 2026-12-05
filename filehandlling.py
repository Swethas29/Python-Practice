#1. List Index Handling
students = ["Swetha", "Arun", "Priya", "Naveen", "Varsha"]

try:
    index = int(input("Enter the index number: "))
    print("Student Name:", students[index])

except ValueError:
    print("Invalid input! Please enter a number.")

except IndexError:
    print("Invalid index! Please enter an index between 0 and 4.")


#Filehandling1
name = input("Enter student name: ")
age = input("Enter student age: ")
course = input("Enter student course: ")

# Writing details into a file
f = open("student.txt", "w")

f.write("Student Name: " + name + "\n")
f.write("Age: " + age + "\n")
f.write("Course: " + course + "\n")

f.close()

# Reading details from the file
f = open("student.txt", "r")

print("\nStudent Details:")
print(f.read())
f.close()


#filehandling2
# Creating and writing 5 sentences
f = open("notes.txt", "w")

f.write("Python is a programming language.\n")
f.write("Python supports object-oriented programming.\n")
f.write("Lists are mutable in Python.\n")
f.write("Tuples are immutable in Python.\n")
f.write("File handling is used to read and write files.\n")
f.close()

# Reading the file
f = open("notes.txt", "r")

print("File Contents:")
print(f.read())
f.close()

# Counting total number of lines
f = open("notes.txt", "r")
lines = f.readlines()
print("Total Number of Lines:", len(lines))

f.close()
