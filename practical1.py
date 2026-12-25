name = input("Enter Name: ")
dept = input("Enter Department: ")
year = input("Enter Year: ")
sem = input("Enter Semester: ")
section = input("Enter Section: ")
roll = input("Enter Roll Number: ")

print("Enter marks of 5 subjects:")
m1 = int(input("Subject 1: "))
m2 = int(input("Subject 2: "))
m3 = int(input("Subject 3: "))
m4 = int(input("Subject 4: "))
m5 = int(input("Subject 5: "))

total = m1 + m2 + m3 + m4 + m5
percentage = total / 5

print("\n----- STUDENT MARKSHEET -----")
print("Name:", name)
print("Department:", dept)
print("Year:", year)
print("Semester:", sem)
print("Section:", section)
print("Roll Number:", roll)
print("Total Marks:", total, "/ 500")
print("Percentage:", percentage, "%")