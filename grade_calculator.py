student_Name = input("Enter student name: ")
math_marks = int(input("Enter Maths marks: "))
python_marks = int(input("Enter Python marks: "))
english_marks = int(input("Enter English marks: "))
  
if (math_marks < 0 or math_marks > 100 or
    python_marks < 0 or python_marks > 100 or
    english_marks < 0 or english_marks > 100):
    print("Invalid marks entered!")
else:
  total_marks = math_marks + python_marks + english_marks
  average = total_marks/3
  if average >= 90:
    grade = 'A'
  elif average >= 80:
    grade = 'B'
  elif average >= 70:
    grade ='C'
  elif average >= 60:
    grade = 'D'
  else:
   grade = 'F'
  print("----- STUDENT REPORT -----")
  print(f"Name: {student_Name}")
  print(f"Total Marks: {total_marks}")
  print(f"Average: {average}")
  print(f"Grade: {grade}")