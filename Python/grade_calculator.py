# practicing list concepts and operators

studentScores = [80, 75, 70, 84, 60]
averageScore = sum(studentScores)/len(studentScores)
print(averageScore)
if averageScore >= 80: # puts scores into graded bands and adds "+" if last digit >= 5
    grade = "A"
elif averageScore >= 70:
    grade = "B"
elif averageScore >= 60:
    grade = "C"
elif averageScore >= 50:
    grade = "D"

if averageScore % 10 >= 5: # updates grade with "+" if remainder >= 5
    grade += "+"


print(f"The student's score is {averageScore} and their grade is {grade}") # using f-string to output the data
