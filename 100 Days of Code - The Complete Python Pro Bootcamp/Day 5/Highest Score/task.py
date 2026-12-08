student_scores = [150, 142, 185, 120, 171, 184, 149, 24, 59, 68, 199, 78, 65, 89, 86, 55, 91, 64, 89]
print(range(1, 10))

total_exam_score = sum(student_scores)
total_students= len(student_scores)
average_score = total_exam_score / total_students
max_score = max(student_scores)

print(total_students)
print(total_exam_score)
print(average_score)
print(max_score)

sum = 0
for score in student_scores:
    sum += score

print(sum)

max = 0
for score in student_scores:
    if score > max:
        max = score

print(max)
