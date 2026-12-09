# Practicing using tuples, sets and frozen sets

students = ("John", "Jake", "Dave", "Anna", "Ellie") # tuples containing student data
ages = (18, 19, 20, 20, 18)
grades = ("A", "B", "D", "B", "A")

print("Total number of students:", len(students)) # returns length of students tuple
try: 
    searchTerm = input("Enter student to search:")
    print(students.index(searchTerm)) # returns index of searchTerm value if it exists in students
except:
    print("Student not found") # error message if student name not found
    exit()
    

studentIDs = {101, 102, 103, 104, 105} # set of values for student IDs, frozen set of courses
courses = frozenset({"Chemistry", "Maths", "Physics"})
newIDs = {106, 107}
studentIDs.update(newIDs) # using update method to join two sets
print("Updated IDs....", studentIDs)

newID = int(input("New student ID:")) 
studentIDs.add(newID) # using add method to add a new ID to studentIDs
completedCourse = {input("Enter completed course")}
remainingCourses = courses - completedCourse # using - operator to return courses from the first set that are not in the second set

print("Student IDs....", studentIDs)
print("Remaining courses....", remainingCourses)

