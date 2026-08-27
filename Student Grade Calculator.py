5# Student Grade Calculator

print("===== Student Grade Calculator =====")

# Number of subjects
n = int(input("Enter the number of subjects: "))

marks = []

# Get marks for each subject
for i in range(n):
    while True:
        mark = float(input(f"Enter marks for Subject {i + 1} (0-100): "))

        # Validate marks
        if 0 <= mark <= 100:
            marks.append(mark)
            break
        else:
            print("Invalid marks! Please enter marks between 0 and 100.")

# Calculate total and percentage
total = sum(marks)
percentage = total / n

# Assign grade
if percentage >= 90:
    grade = "A+"
elif percentage >= 80:
    grade = "A"
elif percentage >= 70:
    grade = "B"
elif percentage >= 60:
    grade = "C"
elif percentage >= 50:
    grade = "D"
elif percentage >= 40:
    grade = "E"
else:
    grade = "F"

# Display results
print("\n===== Student Result =====")
print("Total Marks:", total, "/", n * 100)
print("Percentage:", round(percentage, 2), "%")
print("Grade:", grade)