'''
Jacob Haslam
IS 303 - A03

Grade Report
This program collects students scores and produces a grade summary by accumulating totals, finding 
highest/lowest scores, and counting scores above a threshold.


Inputs:
- Number of students (Integer)
- Name (string)
- Score (float)

Processes:
- Collect student data into a list of dictionaries
- Calculate total score to find the average score
- Calculate the highest score, lowest score (min/max)
- Filter through and find the number of students with scores above a certain threshold (90%)

Outputs:
- A list of all of the students and their scores
- Number of total scores 
- Average score
- Highest score
- Lowest score
- Number of students with scores above 90% (A grade)

'''

# Inputs: 
num_students = int(input("Enter the number of students in the class: "))
student_data = []

# Using a for loop to collect student names and scores
for number in range(num_students):
    print(f"Student {number + 1}:")
    name = input("Enter the student's name: ")
    score = float(input("Enter the student's score: "))

# Here we store data in dictionary and append to a list
    student_data.append({"name": name, "score": score})

# Process:
# Im going to start with accumulator first
Total_score = 0
for student in student_data:
    Total_score += student["score"]
Average_score = Total_score / num_students 

# Max/Min scores for the students 
Highest_student = student_data[0]
lowest_student = student_data[0]
for student in student_data:
    if student["score"] > Highest_student["score"]:
        Highest_student = student
    if student["score"] < lowest_student["score"]:
        lowest_student = student

# Filter pattern and count of students with scores above 90%
a_grade_students = []
threshold = 90
for student in student_data:
    if student["score"] >= threshold:
        a_grade_students.append(student["name"])

# Outputs:
print("\n" + "-" * 30 + "\n")
print("Grade Report Summary:")
print("\n" + "-" * 30 + "\n")

# Display all of the records
for students in student_data:
    print(f"{students['name']}: {students['score']}")

print("\n" + "-" * 30 + "\n")

# Now we display the stats that you want to see
print(f"Class Average Score: {Average_score:.2f}")
print(f"Highest Score: {Highest_student['score']} by {Highest_student['name']}   -   Good Job!")
print(f"Lowest Score: {lowest_student['score']} by {lowest_student['name']}   -   Come talk to me if you need help.")
print(f"Number of students with A grade (90% or above): {len(a_grade_students)}")